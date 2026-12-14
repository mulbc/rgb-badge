#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independently reconstruct the column routing trial in memory."""
import argparse
import json
import runpy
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
        'U1': ('27', [79400000, 9700000]),
        'R4': ('1', right['module_front_capture_iu']),
    }
    return left


def verify(plan, capture_count):
    assert source.sha(source.OUTPUT) == source.BOARD_SHA
    retired = {row['uuid']: row['signature'] for row in plan['retired_copper']}
    additions = plan['added_copper']
    old = pcb.LoadBoard(str(source.OUTPUT))
    trial = pcb.LoadBoard(str(source.OUTPUT))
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
    assert len(groups) == 197 and len(original_attached) == 20245
    for _ in range(3):
        pcb.ZONE_FILLER(trial).Fill(trial.Zones())
        trial.BuildConnectivity()
        current_pads, current, attached = source.components(trial)
        lookup = {uid: (group, copper) for group, (_, copper) in current.items() for uid in group}
        for group, (anchor, copper) in groups.items():
            connected, retained = lookup[anchor]
            assert group <= connected and copper - retired.keys() <= retained, pads[anchor].GetNetname()
        assert attached == items.keys() and len(items) == plan['current_copper_items']
        assert trial.GetConnectivity().GetUnconnectedCount(False) == len(current) - 188 == 9
        for name, count in [('COL_05_B', 17), ('ROW_SEL_00', 3), ('MODE_BOOT_N', 6)]:
            members = {uid for uid, pad in current_pads.items() if pad.GetNetname() == name}
            assert len(members) == count and lookup[next(iter(members))][0] == members
        ports = plan.get('endpoint_ports', {})
        for reference, (number, position) in ports.items():
            part = trial.FindFootprintByReference(reference)
            pad = next(item for item in part.Pads() if item.GetNumber() == number)
            front = next(uid for uid, row in added.items() if
                         row['signature'] == ['via', 'LED_LAT', *position, 'F.Cu', 'In1.Cu', 300000, 100000])
            assert front in lookup[pad.m_Uuid.AsString()][1]
        source.original_via_faces(trial)
        source.ground_faces(trial)
    assert source.sha(source.OUTPUT) == source.BOARD_SHA
    for suffix, digest in source.PROFILES.items():
        assert source.sha(source.OUTPUT.with_suffix(suffix)) == digest
    print(f'Three nine-open refills preserve each original pad group and {20245-len(retired)} retained conductors')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--latch-endpoints', action='store_true', help='Check both verified latch endpoint accesses')
    if parser.parse_args().latch_endpoints:
        verify(load_latch_endpoints(), capture_count=31)
    else:
        checks = runpy.run_path(str(source.ROOT / 'tools/check-restored-column-routing-plan.py'))
        verify(checks['load_plan'](), capture_count=18)

if __name__ == '__main__':
    main()
