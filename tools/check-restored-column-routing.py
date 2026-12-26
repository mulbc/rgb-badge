#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independently reconstruct additive and scoped routing trials in memory."""
import argparse
import json
import runpy
import shutil
import subprocess
import pcbnew as pcb
import routing_heartbeat as source

def load_latch_endpoints():
    folder = source.ROOT / 'mechanical/review'
    driver = folder / 'latch-front-access-study.json'
    module = folder / 'latch-module-front-access-study.json'
    assert source.sha(driver) == '92d9a1c5206e88526061d99427c4e3918932ed886e994d9a511b69829961a490'
    assert source.sha(module) == '9e83d8cf81e71531fe564c55f12b6283b2ed92aea972f271e304e18a39a554a7'
    left = json.loads(driver.read_text())
    right = json.loads(module.read_text())
    assert left['source_sha256'] == right['source_sha256'] == source.BOARD_SHA
    assert right['parent_study_sha256'] == source.sha(driver)
    for endpoint in (left, right):
        assert endpoint['native_opens'] == endpoint['physical_opens'] == 9
        assert not any(endpoint[key] for key in
                       ('selected', 'pcb_written', 'complete_signal_join', 'fabrication_release_allowed'))
    left['added_copper'] += right['added_copper']
    left['current_copper_items'] = right['combined_copper_items']
    left['endpoint_ports'] = {
        ('U1', '27'): (79400000, 9700000),
        ('R4', '1'): right['module_front_capture_iu'],
    }
    return left


def load_display_control_endpoints():
    folder = source.ROOT / 'mechanical/review'
    recipes = [
        ('clear', '4dc8c81c5965db1ec73a8ad1dd52f14d19f089d6b966077b17efc2d12ebfe77e',
         (13250000, 2200000), (103400000, 20500000)),
        ('seen', '1eabe1c427263623f1919e8f9b93de4c237a3bb3c97f59d827cdfca95e29c1c2',
         (10250000, 2200000), (112800000, 25600000)),
    ]
    added = {}
    ports = {}
    for name, digest, origin, destination in recipes:
        path = folder / f'{name}-front-access-plan.json'
        assert source.sha(path) == digest
        recipe = json.loads(path.read_text())
        assert recipe['source_sha256'] == source.BOARD_SHA
        assert recipe['native_opens'] == recipe['physical_opens'] == 9
        assert not any(recipe[key] for key in ('retired_copper', 'selected',
                                              'complete_signal_join', 'fabrication_release_allowed'))
        for row in recipe['added_copper']:
            assert added.setdefault(row['uuid'], row) == row
        for key, position in [('source_port', origin), ('target_port', destination)]:
            reference, number = recipe[key]
            ports[reference, number] = position
    assert len(added) == 46 and len(ports) == 4
    return dict(added_copper=list(added.values()), retired_copper=[],
                current_copper_items=20291, endpoint_ports=ports)


def move_lower_edge(board, old_y, new_y):
    moved = 0
    for edge in board.GetDrawings():
        if edge.GetLayer() != pcb.Edge_Cuts:
            continue
        for point, setter in [(edge.GetStart(), edge.SetStart), (edge.GetEnd(), edge.SetEnd)]:
            if point.y == old_y:
                setter(pcb.VECTOR2I(point.x, new_y))
                moved += 1
    outline = pcb.SHAPE_POLY_SET()
    assert moved == 4 and board.GetBoardPolygonOutlines(outline, False)
    assert (outline.BBox().GetWidth(), outline.BBox().GetHeight()) == (114000000, new_y)


def load_wider_clear_study():
    path = source.ROOT / 'mechanical/review/wider-clear-routing-study.json'
    assert source.sha(path) == '383788e8fa6555e09c78fe8e385b9c36183aa794fe838f0d88983e3189031a39'
    plan = json.loads(path.read_text())
    assert plan['source_sha256'] == source.BOARD_SHA
    assert plan['native_opens'] == plan['physical_opens'] == 8
    assert plan['completed_net'] == 'DISPLAY_CLEAR_OK' and not plan['retired_copper']
    assert not any(plan[key] for key in ('selected', 'fabrication_release_allowed'))
    return plan


def verify(plan, capture_count, parent=source.OUTPUT):
    parent_sha = plan.get('source_sha256', source.BOARD_SHA)
    assert source.sha(parent) == parent_sha
    retired = {row['uuid']: row['signature'] for row in plan['retired_copper']}
    additions = plan['added_copper']
    old = pcb.LoadBoard(str(parent))
    trial = pcb.LoadBoard(str(parent))
    if 'outline_mm' in plan:
        assert plan['outline_mm'] == [114, 33]
        move_lower_edge(trial, 32500000, 33000000)
    signature = source.helper()['signature']
    held = []
    for track in list(trial.GetTracks()):
        uid = track.m_Uuid.AsString()
        if uid in retired:
            assert list(signature(trial, track)) == retired[uid]
            trial.Remove(track)
            held.append(track)
    assert len(held) == len(retired)

    add = runpy.run_path(str(source.ROOT / 'tools/generate-gauge-supply-routing.py'))['add']
    for row in additions:
        add(trial, row)
    added = {row['uuid']: row for row in additions}
    original_items = {track.m_Uuid.AsString(): track for track in old.GetTracks()}
    items = {track.m_Uuid.AsString(): track for track in trial.GetTracks()}
    assert original_items.keys() - items.keys() == retired.keys()
    assert items.keys() - original_items.keys() == added.keys()
    for uid in original_items.keys() - retired.keys():
        before, after = original_items[uid], items[uid]
        assert signature(old, before) == signature(trial, after)
        if isinstance(before, pcb.PCB_VIA):
            assert before.GetViaType() == after.GetViaType()
    for uid, row in added.items():
        track = items[uid]
        assert list(signature(trial, track)) == row['signature']
        if isinstance(track, pcb.PCB_VIA):
            assert int(track.GetViaType()) == row['via_type']
        else:
            assert row['via_type'] is None and track.GetWidth() == 200000

    access = runpy.run_path(str(source.ROOT / 'tools/check-boot-bypass-access.py'))
    assert access['full_captures'](trial, added, expected=capture_count) == capture_count
    source.hole_audit(trial, added)
    pads, groups, original_attached = source.components(old)
    assert len(groups) == plan.get('original_groups', 197)
    assert len(original_attached) == plan.get('original_copper', 20245)
    endpoint_faces = []
    for (reference, number), position in plan.get('endpoint_ports', {}).items():
        part = trial.FindFootprintByReference(reference)
        pad = next(item for item in part.Pads() if item.GetNumber() == number)
        front, = [uid for uid, row in added.items() if
                  row['signature'] == ['via', pad.GetNetname(), *position,
                                       'F.Cu', 'In1.Cu', 300000, 100000]]
        endpoint_faces.append((pad.m_Uuid.AsString(), front))
    captures = plan.get('known_captures', [])
    if 'known_capture' in plan:
        captures = [*captures, plan['known_capture']]
    for capture in captures:
        part = trial.FindFootprintByReference(capture['reference'])
        pad = next(item for item in part.Pads() if item.GetNumber() == capture['pad'])
        via = items[capture['uuid']]
        assert capture['uuid'] in added and isinstance(via, pcb.PCB_VIA)
        assert via.GetNetCode() == pad.GetNetCode()
        endpoint_faces.append((pad.m_Uuid.AsString(), capture['uuid']))
    expected_opens = plan.get('physical_opens', 9)
    completed_nets = dict(plan.get('completed_nets', {}))
    if plan.get('completed_net'):
        completed_nets[plan['completed_net']] = plan.get('completed_net_pads', 4)
    for _ in range(3):
        pcb.ZONE_FILLER(trial).Fill(trial.Zones())
        trial.BuildConnectivity()
        current_pads, current, attached = source.components(trial)
        lookup = {uid: (group, copper) for group, (_, copper) in current.items() for uid in group}
        for group, (anchor, copper) in groups.items():
            connected, retained = lookup[anchor]
            assert group <= connected and copper - retired.keys() <= retained, pads[anchor].GetNetname()
        assert attached == items.keys() and len(items) == plan['current_copper_items']
        assert trial.GetConnectivity().GetUnconnectedCount(False) == len(current) - 188 == expected_opens
        for name, count in [('COL_05_B', 17), ('ROW_SEL_00', 3), ('MODE_BOOT_N', 6)]:
            members = {uid for uid, pad in current_pads.items() if pad.GetNetname() == name}
            assert len(members) == count and lookup[next(iter(members))][0] == members
        for pad, front in endpoint_faces:
            assert front in lookup[pad][1]
        for net, pad_count in completed_nets.items():
            members = {uid for uid, pad in current_pads.items() if pad.GetNetname() == net}
            assert len(members) == pad_count
            assert lookup[next(iter(members))][0] == members
        source.original_via_faces(trial)
        source.ground_faces(trial)
    assert source.sha(parent) == parent_sha
    for suffix, digest in source.PROFILES.items():
        assert source.sha(parent.with_suffix(suffix)) == digest
    print(f'Three refills at {expected_opens} opens preserve every original pad group '
          f'and {len(original_attached)-len(retired)} retained conductors')
    return trial


def verify_bridge_study(parent, include_gauge=False, include_sclk=False, include_latch=False):
    plan_path = source.ROOT / 'mechanical/review/th1-six-open-bridge-study.json'
    th1_digest = '2f0fbca4136c70fff9733ad2cb8aa61726ee11fb757f0912342638e1ef1e602c'
    assert source.sha(plan_path) == th1_digest
    plan = json.loads(plan_path.read_text())
    assert not any(plan[key] for key in ('selected', 'fabrication_release_allowed'))
    capture_count = 16
    trial_name = 'th1-six-open-trial'
    if include_gauge or include_sclk or include_latch:
        gauge_path = plan_path.with_name('gauge-five-open-bridge-study.json')
        gauge_digest = '19dc3fdfaf1bac1f13952c3490839cdd6115b2365122be667735447bd5d2371b'
        assert source.sha(gauge_path) == gauge_digest
        gauge = json.loads(gauge_path.read_text())
        assert gauge['parent_study_sha256'] == th1_digest
        assert not any(gauge[key] for key in ('selected', 'fabrication_release_allowed'))
        plan['added_copper'] += gauge['added_copper']
        for key in ('current_copper_items', 'physical_opens', 'completed_nets'):
            plan[key] = gauge[key]
        capture_count = 35
        trial_name = 'gauge-five-open-trial'
    if include_sclk or include_latch:
        clock_path = plan_path.with_name('sclk-four-open-bridge-study.json')
        assert source.sha(clock_path) == '437dae5cebb9df114c32c8063dbf52a7921e93debc1e7c1d1d0833d313573156'
        clock = json.loads(clock_path.read_text())
        assert clock['parent_study_sha256'] == gauge_digest
        assert not any(clock[key] for key in ('selected', 'fabrication_release_allowed'))
        for key in ('added_copper', 'retired_copper', 'known_captures'):
            plan[key] += clock[key]
        for key in ('current_copper_items', 'physical_opens', 'completed_nets'):
            plan[key] = clock[key]
        capture_count = 93
        trial_name = 'sclk-four-open-trial'
    if include_latch:
        latch_path = plan_path.with_name('latch-offset-inner-access-study.json')
        assert source.sha(latch_path) == 'd456692946133f7a9a7716408238360461e514e54c65bed4d747bbee8e9b16f4'
        latch = json.loads(latch_path.read_text())
        assert latch['parent_study_sha256'] == source.sha(clock_path)
        assert not any(latch[key] for key in ('selected', 'fabrication_release_allowed'))
        retired_latch, = latch['retired_copper']
        assert retired_latch in plan['added_copper']
        plan['added_copper'].remove(retired_latch)
        plan['added_copper'] += latch['added_copper']
        plan['known_captures'] = [row for row in plan['known_captures']
                                  if row['uuid'] != retired_latch['uuid']]
        clock_capture, = [row['uuid'] for row in latch['added_copper']
                          if row['signature'][:2] == ['via', 'LED_SCLK']]
        plan['known_captures'] += [
            dict(reference='U1', pad='28', uuid=clock_capture),
            dict(reference='U1', pad='27', uuid=latch['lat_inner_capture']),
        ]
        plan['current_copper_items'] += len(latch['added_copper']) - 1
        capture_count = 95
        trial_name = 'latch-offset-inner-access'
    trial = verify(plan, capture_count=capture_count, parent=parent)

    ground = next(zone for zone in trial.Zones()
                  if zone.GetNetname() == 'GND' and zone.GetLayer() == pcb.In2_Cu)
    ground_fill = ground.GetFilledPolysList(pcb.In2_Cu)
    items = {track.m_Uuid.AsString(): track for track in trial.GetTracks()}
    for uid in plan['preserved_in2_ground_vias']:
        via = items[uid]
        face = pcb.SHAPE_CIRCLE(via.GetPosition(), via.GetWidth(pcb.In2_Cu) // 2)
        assert ground_fill.Collide(face, 0), f'Existing In2 ground contact lost at {uid}'
    if include_sclk or include_latch:
        vled = next(zone for zone in trial.Zones()
                    if zone.GetNetname() == 'VLED' and zone.GetLayer() == pcb.In1_Cu)
        via = items[clock['vled_in1_face']]
        face = pcb.SHAPE_CIRCLE(via.GetPosition(), via.GetWidth(pcb.In1_Cu) // 2)
        assert vled.GetFilledPolysList(pcb.In1_Cu).Collide(face, 0)

    build = parent.parent.parent / 'build/th1-bridge-replay'
    build.mkdir(parents=True, exist_ok=True)
    output = build / (trial_name + '.kicad_pcb')
    assert pcb.SaveBoard(str(output), trial)
    for suffix in source.PROFILES:
        shutil.copyfile(parent.with_suffix(suffix), output.with_suffix(suffix))
    library_table = (parent.parent / 'fp-lib-table').read_text()
    (build / 'fp-lib-table').write_text(
        library_table.replace('${KIPRJMOD}/../footprints/', '${KIPRJMOD}/../../footprints/'))
    assert source.fixed_structure(output) == source.fixed_structure(parent)
    old_copper = source.serialized_copper(parent)
    new_copper = source.serialized_copper(output)
    retired = {row['uuid'] for row in plan['retired_copper']}
    added = {row['uuid'] for row in plan['added_copper']}
    assert old_copper.keys() - new_copper.keys() == retired
    assert new_copper.keys() - old_copper.keys() == added
    assert all(old_copper[uid] == new_copper[uid] for uid in old_copper.keys() - retired)

    cli = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
    ledgers = []
    for board_path, opens in ((parent, 7), (output, plan['physical_opens'])):
        report_path = build / (board_path.stem + '.drc.json')
        subprocess.run([cli, 'pcb', 'drc', '--format', 'json', '--output',
                        str(report_path), str(board_path)], check=True)
        report = json.loads(report_path.read_text())
        assert len(report['unconnected_items']) == opens
        for finding in report['violations']:
            finding['items'].sort(key=lambda item: json.dumps(item, sort_keys=True))
        if include_latch and board_path == output:
            pending, = [row for row in report['violations'] if row['type'] == 'via_dangling'
                        and [item['uuid'] for item in row['items']] == [latch['lat_inner_capture']]]
            report['violations'].remove(pending)
        ledgers.append(sorted(json.dumps(item, sort_keys=True) for item in report['violations']))
    assert len(ledgers[0]) == 104 and ledgers[0] == ledgers[1]
    print(f'Both original In2 ground faces and 104 inherited findings verified at {output}')

    original = pcb.LoadBoard(str(parent))
    inverse = pcb.LoadBoard(str(output))
    removed = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in added]
    assert len(removed) == len(added)
    for track in removed:
        inverse.Remove(track)
    add = runpy.run_path(str(source.ROOT / 'tools/generate-gauge-supply-routing.py'))['add']
    for row in plan['retired_copper']:
        add(inverse, dict(row, via_type=None))
    inverse_zones = {zone.m_Uuid.AsString(): zone for zone in inverse.Zones()}
    assert inverse_zones.keys() == {zone.m_Uuid.AsString() for zone in original.Zones()}
    pcb.ZONE_FILLER(inverse).Fill(inverse.Zones())
    inverse.BuildConnectivity()
    assert inverse.GetConnectivity().GetUnconnectedCount(False) == 7
    for zone in original.Zones():
        layer = zone.GetLayer()
        delta = pcb.SHAPE_POLY_SET(zone.GetFilledPolysList(layer))
        delta.BooleanXor(inverse_zones[zone.m_Uuid.AsString()].GetFilledPolysList(layer))
        assert not delta.OutlineCount(), f'Inverse fill changed at {zone.m_Uuid.AsString()}'
    inverse_path = build / (trial_name + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(inverse_path), inverse)
    assert source.serialized_copper(inverse_path) == old_copper
    assert source.fixed_structure(inverse_path) == source.fixed_structure(parent)
    print('Inverse restores the original seven opens, copper declarations and filled polygons')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--latch-endpoints', action='store_true', help='Check both verified latch endpoint accesses')
    mode.add_argument('--display-control-endpoints', action='store_true',
                      help='Check the combined clear and seen endpoint accesses')
    mode.add_argument('--wider-clear-study', action='store_true',
                      help='Check the unselected 33 mm clear-signal outline study')
    mode.add_argument('--th1-access-study', action='store_true',
                      help='Check the unselected thermistor access on the seven-open board')
    mode.add_argument('--th1-dual-core-study', action='store_true',
                      help='Check both unselected thermistor core contacts')
    mode.add_argument('--th1-bridge-study', action='store_true',
                      help='Replay and run DRC on the six-open thermistor trial')
    mode.add_argument('--gauge-bridge-study', action='store_true',
                      help='Replay and run DRC on the five-open thermistor and gauge trial')
    mode.add_argument('--sclk-bridge-study', action='store_true',
                      help='Replay and run DRC on the four-open SCLK trial')
    mode.add_argument('--latch-offset-inner-access', action='store_true',
                      help='Replay the latch access through the relocated SCLK capture')
    args = parser.parse_args()
    if args.latch_endpoints:
        verify(load_latch_endpoints(), capture_count=31)
    elif args.display_control_endpoints:
        verify(load_display_control_endpoints(), capture_count=26)
    elif args.wider_clear_study:
        verify(load_wider_clear_study(), capture_count=28)
    elif args.th1_access_study:
        path = source.ROOT / 'mechanical/review/th1-column-access-study.json'
        assert source.sha(path) == '4de1c5dd664c6f666e231aca5b0aeeca29ae4f534e4e550ec5593842fc0e6846'
        plan = json.loads(path.read_text())
        parent = source.OUTPUT.with_name('led-seen-routing-trial-114x33mm.kicad_pcb')
        assert not any(plan[key] for key in ('selected', 'fabrication_release_allowed'))
        verify(plan, capture_count=3, parent=parent)
    elif args.th1_dual_core_study:
        path = source.ROOT / 'mechanical/review/th1-dual-core-access-study.json'
        assert source.sha(path) == '59f3fcd170aa04476597340ca261e02979022c34becdec3db70b720eb39237f8'
        plan = json.loads(path.read_text())
        parent = source.OUTPUT.with_name('led-seen-routing-trial-114x33mm.kicad_pcb')
        assert not any(plan[key] for key in ('selected', 'fabrication_release_allowed'))
        trial = verify(plan, capture_count=8, parent=parent)
        source.new_copper_clearance(trial, dict(poses={}, added_copper=plan['added_copper']))
    elif args.th1_bridge_study or args.gauge_bridge_study or args.sclk_bridge_study or args.latch_offset_inner_access:
        parent = source.OUTPUT.with_name('led-seen-routing-trial-114x33mm.kicad_pcb')
        verify_bridge_study(parent, include_gauge=args.gauge_bridge_study,
                            include_sclk=args.sclk_bridge_study,
                            include_latch=args.latch_offset_inner_access)
    else:
        checks = runpy.run_path(str(source.ROOT / 'tools/check-restored-column-routing-plan.py'))
        verify(checks['load_plan'](), capture_count=18)

if __name__ == '__main__':
    main()
