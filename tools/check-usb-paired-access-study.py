#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the unselected paired USB resistor access trial."""
import argparse
from collections import Counter
import json
import math
import runpy
import shutil
import subprocess
import uuid

import pcbnew as pcb
import routing_heartbeat as source

CLI = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
STUDY_SHA = '250ede265a1f020ebdfa15f92273bb9a2e348a1be64ec474077e4ac9e3f3ba8b'
FRONT_STUDY_SHA = '7e24d75d067dbfaa22e787072ee647e2e521efc11030bf999e714ad1e6ef7b2c'
MIDBOARD_STUDY_SHA = '0e2db7fe14d3dd5560134e94702f6f0e0462d91c26c521db8f8e0c8df7134204'
DPLUS_MIDBOARD_STUDY_SHA = '2a539d4af151117cbcefc52580a27cfdac8c7e5d759813aa8ab508cafb871065'
CONNECTOR_EDGE_STUDY_SHA = 'df89093dc2591481767b0e1edd02eb25e8b903d298d0013bac52b478ee248a07'
R45_EDGE_STUDY_SHA = 'd1c4b7ed95562f36ecf84654a6dbf4384b5cfb95c64d514b31e382a956971d56'
R46_EDGE_STUDY_SHA = '64cad66861bc4d7702caabca309de22635c70da920be43abcd255419ad2643ef'
EDGE_ENVELOPE_SHA = '498cedbd01716f0597a95d076aea489f9c448957bc01037a76356c0f8ee5bf52'
REFERENCE_ACCESS_SHA = '6ece28a0d1bf7c2faf6a1f40ebd8d45f0351e7ce905a06a213c4b16f54036d6c'
LATCH_MODULE_SHA = '9e83d8cf81e71531fe564c55f12b6283b2ed92aea972f271e304e18a39a554a7'
LATCH_DETOURS_SHA = '1189909604b54aaebbe5c5b58095084501a260bd80faba9551425a20c7e92886'
LATCH_TOP_SHA = 'd8004ef52e0fc42711e67150ffdcc7c19747547f34aea1a6b82ea65c143b5e59'
LATCH_ONE_OPEN_SHA = '103d68f5fbf8ac376520fe722788b53ff84c8f6d8cadb24ac9c30e4dea670264'
GCLK_MODULE_SHA = '297b6875a87100fd29c28d2b94b7c000b7999a7bd551527aa9d3d1948123de16'
CLOCK_ZERO_SHA = '32e8d46aa264ca33fa8c287d69ed6bf4437e7ce191a28e7194052d6bb7c0f8be'
LATCH_MODULE_VIA = 'a5fc9944-ecb9-504c-a8a1-23b86cd5c902'


def move_resistors(board, poses, reverse=False):
    assert poses.keys() == {'R45', 'R46'}
    for ref, pose in poses.items():
        footprint = board.FindFootprintByReference(ref)
        before, after = pose['before'], pose['position_iu']
        final_angle = pose['orientation_degrees']
        initial_angle = pose.get('before_orientation_degrees', final_angle)
        if reverse:
            before, after = after, before
            initial_angle, final_angle = final_angle, initial_angle
        assert list(footprint.GetPosition()) == before
        assert footprint.GetOrientationDegrees() == initial_angle
        if pose.get('front_side'):
            initial_layer, final_layer = pcb.B_Cu, pcb.F_Cu
            if reverse:
                initial_layer, final_layer = final_layer, initial_layer
            assert footprint.GetLayer() == initial_layer
            footprint.Flip(footprint.GetPosition(), pcb.FLIP_DIRECTION_LEFT_RIGHT)
            footprint.SetOrientationDegrees(final_angle)
            assert footprint.GetLayer() == final_layer
            assert all(pad.IsOnLayer(final_layer) for pad in footprint.Pads())
        footprint.SetPosition(pcb.VECTOR2I(*after))


def drc(path, expected_opens=4):
    output = path.with_suffix('.drc.json')
    subprocess.run([CLI, 'pcb', 'drc', '--format', 'json', '--output',
                    str(output), str(path)], check=True)
    report = json.loads(output.read_text())
    assert len(report['unconnected_items']) == expected_opens
    findings = report['violations']
    for row in findings:
        row['items'].sort(key=lambda item: json.dumps(item, sort_keys=True))
    return Counter(json.dumps(row, sort_keys=True) for row in findings), findings


def verify_groups(old, trial, retired, captures, *, expected_original_copper=21686,
                  expected_original_groups=192, expected_opens=4, joins=()):
    old_pads, groups, original_copper = source.components(old)
    assert len(groups) == expected_original_groups and len(original_copper) == expected_original_copper
    for _ in range(3):
        pcb.ZONE_FILLER(trial).Fill(trial.Zones())
        trial.BuildConnectivity()
        pads, current, attached = source.components(trial)
        assert pads.keys() == old_pads.keys()
        lookup = {uid: (group, copper) for group, (_, copper) in current.items() for uid in group}
        for group, (anchor, copper) in groups.items():
            connected, retained = lookup[anchor]
            assert group <= connected and copper - retired <= retained, old_pads[anchor].GetNetname()
        for ref, pin, net, via in captures:
            pad = next(q for q in trial.FindFootprintByReference(ref).Pads() if q.GetNumber() == pin)
            assert pad.GetNetname() == net and via in lookup[pad.m_Uuid.AsString()][1]
        for first, second in joins:
            assert second in lookup[first][0]
        assert attached == {track.m_Uuid.AsString() for track in trial.GetTracks()}
        nets = {pad.GetNetname() for pad in pads.values()}
        assert len(nets) == 188
        assert trial.GetConnectivity().GetUnconnectedCount(False) == len(current) - len(nets) == expected_opens
        source.original_via_faces(trial)
        source.ground_faces(trial)


def verify_edge_envelope(board, envelope, captures):
    """Check projected track geometry without adding copper or changing the outline."""
    assert all(envelope[key] is False for key in
               ('selected', 'fabrication_release_allowed', 'outline_changed',
                'reference_plane_qualified'))
    width = envelope['track_width_iu']
    clearance = envelope['clearance_iu']
    layer = pcb.B_Cu
    routes = envelope['routes']
    tips = {net: {uid for _, _, name, uid in captures if name == net} for net in routes}
    shapes = {}
    lengths = {}
    for net, points in routes.items():
        lengths[net] = sum(math.dist(a, b) for a, b in zip(points, points[1:]))
        shapes[net] = [pcb.SHAPE_SEGMENT(pcb.VECTOR2I(*a), pcb.VECTOR2I(*b), width)
                       for a, b in zip(points, points[1:])]
        assert len(tips[net]) == 2
        assert not any(pcb.SHAPE.Collide(a, b, clearance - 10)
                       for i, a in enumerate(shapes[net]) for b in shapes[net][i + 2:])
    assert not any(pcb.SHAPE.Collide(a, b, clearance - 10)
                   for a in shapes['USB_D+'] for b in shapes['USB_D-'])
    lower_edge = max(y for points in routes.values() for _, y in points)
    assert lower_edge + width // 2 + envelope['edge_clearance_iu'] == envelope['minimum_projected_lower_edge_iu']
    outline = pcb.SHAPE_POLY_SET()
    assert board.GetBoardPolygonOutlines(outline, False)
    assert outline.BBox().GetBottom() == 33000000
    upper_limit = min(y for points in routes.values() for _, y in points) - width // 2 - clearance

    contacts = {net: set() for net in routes}
    tracks = list(board.GetTracks())
    shapes_with_boxes = {}
    for net, segments in shapes.items():
        shapes_with_boxes[net] = []
        for segment in segments:
            box = segment.BBox()
            box.Inflate(clearance)
            shapes_with_boxes[net].append((segment, box))
    for item in tracks + [pad for fp in board.GetFootprints() for pad in fp.Pads()]:
        name = item.GetNetname()
        if type(item) is pcb.PCB_TRACK and name in lengths:
            lengths[name] += math.dist(tuple(item.GetStart()), tuple(item.GetEnd()))
        if not item.IsOnLayer(layer) or item.GetBoundingBox().GetBottom() < upper_limit:
            continue
        shape = (pcb.SHAPE_CIRCLE(item.GetPosition(), item.GetWidth(layer) // 2)
                 if isinstance(item, pcb.PCB_VIA) else item.GetEffectiveShape(layer))
        box = shape.BBox()
        for net, segments in shapes_with_boxes.items():
            for segment, expanded in segments:
                if not expanded.Intersects(box):
                    continue
                if name == net:
                    if pcb.SHAPE.Collide(segment, shape, 0):
                        contacts[net].add(item.m_Uuid.AsString())
                else:
                    assert not pcb.SHAPE.Collide(segment, shape, clearance - 10), (net, name)
    assert contacts == tips
    assert abs(lengths['USB_D+'] - lengths['USB_D-']) < 1000
    print('USB projected single return clears existing track and pad copper '
          f'with {lengths["USB_D+"] / 1e6:.3f} mm per net in planar copper', flush=True)


def add_reference_zone(board, study, clearance):
    layer = board.GetLayerID(study['reference_layer'])
    battery_zone, = [zone for zone in board.Zones()
                     if zone.GetLayer() == layer and zone.GetNetname() == '+BAT_PROTECTED_DRAFT']
    priority = battery_zone.GetAssignedPriority() - 1
    assert priority >= 0
    zone = pcb.ZONE(board)
    zone.SetUuid(pcb.KIID(str(uuid.uuid5(uuid.NAMESPACE_URL, 'rgb-badge lower USB reference trial'))))
    zone.SetZoneName('USB lower edge reference trial')
    zone.SetLayer(layer)
    zone.SetNet(board.FindNet('GND'))
    zone.SetAssignedPriority(priority)
    zone.SetPadConnection(pcb.ZONE_CONNECTION_FULL)
    zone.SetLocalClearance(clearance)
    zone.SetMinThickness(battery_zone.GetMinThickness())
    zone.SetIslandRemovalMode(pcb.ISLAND_REMOVAL_MODE_ALWAYS)
    for left, top, right, bottom in study['hypothetical_reference_rectangles_iu']:
        part = pcb.SHAPE_POLY_SET()
        part.NewOutline()
        for x, y in ((left, top), (right, top), (right, bottom), (left, bottom)):
            part.Append(x, y)
        zone.Outline().BooleanAdd(part)
    board.Add(zone)
    return zone


def verify_reference_coverage(fill, routes, limit=None):
    for points in routes.values():
        for a, b in zip(points, points[1:]):
            count = max(1, math.ceil(math.dist(a, b) / 25000))
            for i in range(count):
                x, y = (round(start + (end - start) * (i + 0.5) / count) for start, end in zip(a, b))
                if limit is None or y <= limit:
                    assert fill.Contains(pcb.VECTOR2I(x, y)), (x, y)


def verify_reference_access(path, plan, captures, add):
    """Refill the ground bonds in memory on the existing outline."""
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    study = plan['reference_access']
    envelope = plan['edge_envelope']
    assert all(study[key] is False for key in
               ('selected', 'fabrication_release_allowed', 'reference_strip_added', 'outline_changed'))
    rectangles = study['hypothetical_reference_rectangles_iu']
    for points in envelope['routes'].values():
        for a, b in zip(points, points[1:]):
            assert any(left <= min(a[0], b[0]) <= max(a[0], b[0]) <= right
                       and top <= min(a[1], b[1]) <= max(a[1], b[1]) <= bottom
                       for left, top, right, bottom in rectangles)
    layer = trial.GetLayerID(study['reference_layer'])
    assert layer == pcb.In4_Cu
    clearance = envelope['clearance_iu']
    projected = []
    for left, top, right, bottom in rectangles:
        shape = pcb.SHAPE_RECT(pcb.VECTOR2I(left, top), pcb.VECTOR2I(right, bottom))
        box = shape.BBox()
        box.Inflate(clearance)
        projected.append((shape, box))

    for item in list(trial.GetTracks()) + [pad for fp in trial.GetFootprints() for pad in fp.Pads()]:
        if not item.IsOnLayer(layer) or item.GetNetname() == 'GND':
            continue
        shape = (pcb.SHAPE_CIRCLE(item.GetPosition(), item.GetWidth(layer) // 2)
                 if isinstance(item, pcb.PCB_VIA) else item.GetEffectiveShape(layer))
        box = shape.BBox()
        assert not any(bounds.Intersects(box) and pcb.SHAPE.Collide(region, shape, clearance - 10)
                       for region, bounds in projected), item.m_Uuid.AsString()

    rows = study['ground_bond_copper']
    ids = {row['uuid'] for row in rows}
    assert len(ids) == len(rows) == 35
    captures_on_reference = set()
    for row in rows:
        signature = row['signature']
        assert signature[1] == 'GND'
        if row['via_type'] == 1:
            _, _, x, y, top, bottom, diameter, _ = signature
            assert (top, bottom) == ('In3.Cu', 'In4.Cu')
            capture = diameter // 2
            assert any(left + capture <= x <= right - capture
                       and upper + capture <= y <= lower - capture
                       for left, upper, right, lower in rectangles)
            captures_on_reference.add((x, y))
        add(trial, row)
    assert captures_on_reference == {tuple(outer) for _, outer in study['representative_core_and_outer_sites_iu']}
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=rows))
    ground_contacts = [('C71', '2', 'GND', uid) for uid in sorted(ids)]
    verify_groups(old, trial, set(), captures + ground_contacts,
                  expected_original_copper=len(list(old.GetTracks())))
    print('USB projected reference: six candidate bonds attached to live ground, '
          'four opens and all original copper preserved through three in-memory refills', flush=True)

    projected_zone = add_reference_zone(trial, study, clearance + 25000)
    verify_groups(old, trial, set(), captures + ground_contacts,
                  expected_original_copper=len(list(old.GetTracks())))

    # Only sample the part that can fill on the existing outline.
    # This is a native stress comparison, not a reference-plane acceptance check.
    fill = projected_zone.GetFilledPolysList(layer)
    outline = pcb.SHAPE_POLY_SET()
    assert trial.GetBoardPolygonOutlines(outline, False)
    assert outline.BBox().GetBottom() == 33000000
    limit = fill.BBox().GetBottom()
    assert 32250000 < limit <= 33000000 - envelope['edge_clearance_iu']
    verify_reference_coverage(fill, envelope['routes'], limit)
    print('USB clipped reference stress: lower-priority fill preserves the original '
          'groups at 0.225 mm through three in-memory refills', flush=True)


def verify_inverse_fill(old, inverse, expected_opens=4):
    pcb.ZONE_FILLER(inverse).Fill(inverse.Zones())
    inverse.BuildConnectivity()
    assert inverse.GetConnectivity().GetUnconnectedCount(False) == expected_opens
    zones = {zone.m_Uuid.AsString(): zone for zone in old.Zones()}
    restored = {zone.m_Uuid.AsString(): zone for zone in inverse.Zones()}
    assert zones.keys() == restored.keys()
    for uid, zone in restored.items():
        layer = zone.GetLayer()
        delta = pcb.SHAPE_POLY_SET(zone.GetFilledPolysList(layer))
        delta.BooleanXor(zones[uid].GetFilledPolysList(layer))
        assert not delta.OutlineCount()


def verify_wider_trial(path, plan, captures, expected_drc, add, move_edge):
    """Build the unselected pair and ground reference under the ignored build tree."""
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    move_edge(trial, 33000000, 34000000)
    study = plan['reference_access']
    envelope = plan['edge_envelope']
    rows = list(study['ground_bond_copper'])
    for net, points in envelope['routes'].items():
        for a, b in zip(points, points[1:]):
            signature = ['track', net, *a, *b, 'B.Cu', envelope['track_width_iu']]
            rows.append(dict(uuid=str(uuid.uuid5(uuid.NAMESPACE_URL, 'usb 114x34 ' + repr(signature))),
                             signature=signature, via_type=None))
    ids = {row['uuid'] for row in rows}
    assert len(ids) == len(rows) == 42
    for row in rows:
        add(trial, row)
    zone = add_reference_zone(trial, study, envelope['clearance_iu'])
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=rows))
    by_net = {}
    for ref, number, net, _ in captures:
        if net in envelope['routes']:
            pad, = [q for q in trial.FindFootprintByReference(ref).Pads() if q.GetNumber() == number]
            by_net.setdefault(net, []).append(pad.m_Uuid.AsString())
    assert by_net.keys() == envelope['routes'].keys()
    assert all(len(pads) == 2 for pads in by_net.values())
    ground = [('C71', '2', 'GND', row['uuid']) for row in study['ground_bond_copper']]
    verify_groups(old, trial, set(), captures + ground,
                  expected_original_copper=len(list(old.GetTracks())), expected_opens=2,
                  joins=by_net.values())

    layer = zone.GetLayer()
    fill = zone.GetFilledPolysList(layer)
    assert fill.OutlineCount() == 1
    verify_reference_coverage(fill, envelope['routes'])
    for _, outer in study['representative_core_and_outer_sites_iu']:
        capture = pcb.SHAPE_CIRCLE(pcb.VECTOR2I(*outer), 150000)
        assert fill.Collide(capture, 0)
    result = path.with_name(path.stem + '-114x34mm.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert all(copper[uid] == row for uid, row in original.items())
    ledger, _ = drc(result, expected_opens=2)
    assert ledger == expected_drc

    inverse = pcb.LoadBoard(str(result))
    removed = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in ids]
    assert len(removed) == len(ids)
    for track in removed:
        inverse.Remove(track)
    ref_zone, = [item for item in inverse.Zones() if item.m_Uuid == zone.m_Uuid]
    inverse.Remove(ref_zone)
    move_edge(inverse, 34000000, 33000000)
    verify_inverse_fill(old, inverse)
    restored = result.with_name(result.stem + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(restored), inverse)
    assert source.serialized_copper(restored) == original
    assert source.fixed_structure(restored) == source.fixed_structure(path)
    print(f'{result.name}: two opens through three refills, {sum(ledger.values())} findings, '
          f'{fill.Area() / 1e12:.3f} mm² of continuous reference and exact inverse', flush=True)
    if plan.get('latch_column_detours'):
        verify_latch_column_detours(result, ledger, add, plan.get('latch_one_open'))


def verify_latch_column_detours(path, baseline, add, one_open):
    review = source.ROOT / 'mechanical/review'
    detours_path = review / 'latch-alternate-column-detours-study.json'
    module_path = review / 'latch-module-front-access-study.json'
    assert source.sha(detours_path) == LATCH_DETOURS_SHA
    assert source.sha(module_path) == LATCH_MODULE_SHA
    detours = json.loads(detours_path.read_text())
    module = json.loads(module_path.read_text())
    assert all(not plan['selected'] and not plan['fabrication_release_allowed']
               for plan in (detours, module))
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    retired = {row['uuid']: row for row in detours['retired_copper']}
    removed = [track for track in trial.GetTracks() if track.m_Uuid.AsString() in retired]
    assert len(removed) == len(retired) == 4
    signature = source.helper()['signature']
    for track in removed:
        assert list(signature(trial, track)) == retired[track.m_Uuid.AsString()]['signature']
        trial.Remove(track)
    additions = detours['added_copper'] + module['added_copper']
    ids = {row['uuid'] for row in additions}
    assert len(ids) == len(additions)
    for row in additions:
        add(trial, row)

    alternate, = [row['uuid'] for row in detours['added_copper']
                  if row['signature'][:2] == ['via', 'LED_LAT']]
    captures = [('U1', '27', 'LED_LAT', alternate)]
    captures.extend(('R4', '1', 'LED_LAT', row['uuid']) for row in module['added_copper'])
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=additions))
    verify_groups(old, trial, retired.keys(), captures,
                  expected_original_copper=len(list(old.GetTracks())),
                  expected_original_groups=190, expected_opens=2)
    reference, = [zone for zone in trial.Zones()
                  if zone.GetZoneName() == 'USB lower edge reference trial']
    original_reference = next(zone for zone in old.Zones() if zone.m_Uuid == reference.m_Uuid)
    layer = reference.GetLayer()
    delta = pcb.SHAPE_POLY_SET(reference.GetFilledPolysList(layer))
    delta.BooleanXor(original_reference.GetFilledPolysList(layer))
    assert not delta.OutlineCount()

    result = path.with_name(path.stem + '-latch-column-detours.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert original.keys() - copper.keys() == retired.keys()
    assert all(copper[uid] == original[uid] for uid in copper.keys() & original.keys())
    assert source.fixed_structure(result) == source.fixed_structure(path)
    ledger, _ = drc(result, expected_opens=2)
    extra = [json.loads(row) for row in (ledger - baseline).elements()]
    assert not baseline - ledger and len(extra) == 2
    assert all(row['type'] == 'via_dangling' and len(row['items']) == 1 for row in extra)
    assert {row['items'][0]['uuid'] for row in extra} == {
        alternate, LATCH_MODULE_VIA}

    inverse = pcb.LoadBoard(str(result))
    removed = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in ids]
    assert len(removed) == len(ids)
    for track in removed:
        inverse.Remove(track)
    for row in retired.values():
        add(inverse, row)
    verify_inverse_fill(old, inverse, expected_opens=2)
    restored = result.with_name(result.stem + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(restored), inverse)
    assert source.serialized_copper(restored) == original
    assert source.fixed_structure(restored) == source.fixed_structure(path)
    print(f'{result.name}: three restored columns, two opens, '
          f'{sum(ledger.values())} findings and exact inverse', flush=True)
    verify_latch_top_margin(result, ledger, add, one_open)


def verify_latch_top_margin(path, baseline, add, one_open):
    recipe = source.ROOT / 'mechanical/review/latch-module-top-margin-access-study.json'
    assert source.sha(recipe) == LATCH_TOP_SHA
    plan = json.loads(recipe.read_text())
    assert plan['parent_study_sha256'] == LATCH_DETOURS_SHA
    assert not plan['selected'] and not plan['fabrication_release_allowed']
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    additions = plan['added_copper']
    ids = {row['uuid'] for row in additions}
    assert len(additions) == len(ids) == 10
    for row in additions:
        add(trial, row)
    captures = [('R4', '1', 'LED_LAT', row['uuid']) for row in additions]
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=additions))
    verify_groups(old, trial, set(), captures,
                  expected_original_copper=len(list(old.GetTracks())),
                  expected_original_groups=190, expected_opens=2)

    result = path.with_name(path.stem + '-module-top-access.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert all(copper[uid] == row for uid, row in original.items())
    assert source.fixed_structure(result) == source.fixed_structure(path)
    ledger, _ = drc(result, expected_opens=2)
    removed, = [json.loads(row) for row in (baseline - ledger).elements()]
    extra, = [json.loads(row) for row in (ledger - baseline).elements()]
    assert removed['type'] == 'via_dangling' and len(removed['items']) == 1
    assert removed['items'][0]['uuid'] == LATCH_MODULE_VIA
    assert extra['type'] == 'track_dangling' and len(extra['items']) == 1
    assert extra['items'][0]['uuid'] == plan['top_track']

    inverse = pcb.LoadBoard(str(result))
    removed_tracks = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in ids]
    assert len(removed_tracks) == len(ids)
    for track in removed_tracks:
        inverse.Remove(track)
    verify_inverse_fill(old, inverse, expected_opens=2)
    restored = result.with_name(result.stem + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(restored), inverse)
    assert source.serialized_copper(restored) == original
    assert source.fixed_structure(restored) == source.fixed_structure(path)
    print(f'{result.name}: module LAT reaches the top margin, two opens, '
          f'{sum(ledger.values())} findings and exact inverse', flush=True)
    if one_open:
        temporary = {plan['top_track'], 'b4c8a128-56b0-5333-a30c-c1674c715cb1',
                     '2646672b-cd27-5056-8494-ba13423386cf'}
        inherited = Counter()
        for item, count in ledger.items():
            if any(marker['uuid'] in temporary for marker in json.loads(item)['items']):
                continue
            inherited[item] = count
        assert sum(inherited.values()) == 104
        verify_latch_one_open(result, inherited, add)


def move_top_edge(board, old_y, new_y, expected_height):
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
    assert (outline.BBox().GetWidth(), outline.BBox().GetHeight()) == (114000000, expected_height)


def verify_latch_one_open(path, inherited, add):
    recipe = source.ROOT / 'mechanical/review/latch-one-open-top-span-study.json'
    assert source.sha(recipe) == LATCH_ONE_OPEN_SHA
    plan = json.loads(recipe.read_text())
    assert plan['parent_study_sha256'] == LATCH_TOP_SHA
    assert not plan['selected'] and not plan['fabrication_release_allowed']
    assert plan['outline_iu'] == [114000000, 35000000]
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    move_top_edge(trial, 0, -1000000, plan['outline_iu'][1])
    retired = {row['uuid']: row for row in plan['retired_copper']}
    removed = [track for track in trial.GetTracks() if track.m_Uuid.AsString() in retired]
    assert len(removed) == len(retired)
    signature = source.helper()['signature']
    for track in removed:
        assert list(signature(trial, track)) == retired[track.m_Uuid.AsString()]['signature']
        trial.Remove(track)
    additions = plan['added_copper']
    ids = {row['uuid'] for row in additions}
    assert len(additions) == len(ids)
    for row in additions:
        add(trial, row)
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=additions))
    latch = [next(pad.m_Uuid.AsString() for pad in trial.FindFootprintByReference(ref).Pads()
                  if pad.GetNumber() == pin) for ref, pin in (('U1', '27'), ('R4', '1'))]
    verify_groups(old, trial, retired.keys(), [],
                  expected_original_copper=len(list(old.GetTracks())),
                  expected_original_groups=190, expected_opens=1, joins=[latch])
    reference, = [zone for zone in trial.Zones()
                  if zone.GetZoneName() == 'USB lower edge reference trial']
    original_reference = next(zone for zone in old.Zones() if zone.m_Uuid == reference.m_Uuid)
    layer = reference.GetLayer()
    delta = pcb.SHAPE_POLY_SET(reference.GetFilledPolysList(layer))
    delta.BooleanXor(original_reference.GetFilledPolysList(layer))
    assert not delta.OutlineCount()

    result = path.with_name('clock-one-open-114x35mm.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert original.keys() - copper.keys() == retired.keys()
    assert all(copper[uid] == original[uid] for uid in copper.keys() & original.keys())
    ledger, _ = drc(result, expected_opens=1)
    assert ledger == inherited
    report = json.loads(result.with_suffix('.drc.json').read_text())
    assert any('Pad 29 [LED_GCLK] of U1' in item['description']
               for item in report['unconnected_items'][0]['items'])

    inverse = pcb.LoadBoard(str(result))
    added_tracks = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in ids]
    assert len(added_tracks) == len(ids)
    for track in added_tracks:
        inverse.Remove(track)
    for row in retired.values():
        add(inverse, row)
    move_top_edge(inverse, -1000000, 0, 34000000)
    verify_inverse_fill(old, inverse, expected_opens=2)
    restored = result.with_name(result.stem + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(restored), inverse)
    assert source.serialized_copper(restored) == original
    assert source.fixed_structure(restored) == source.fixed_structure(path)
    print(f'{result.name}: LAT joined, only GCLK open, '
          f'{sum(ledger.values())} findings and exact inverse', flush=True)
    module_result = verify_gclk_module_access(result, inherited, add)
    verify_clock_zero_open(module_result, inherited, add)


def verify_gclk_module_access(path, inherited, add):
    recipe = source.ROOT / 'mechanical/review/gclk-module-lower-margin-access-study.json'
    assert source.sha(recipe) == GCLK_MODULE_SHA
    plan = json.loads(recipe.read_text())
    assert plan['parent_study_sha256'] == LATCH_ONE_OPEN_SHA
    assert not plan['selected'] and not plan['fabrication_release_allowed']
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    additions = plan['added_copper']
    ids = {row['uuid'] for row in additions}
    assert len(additions) == len(ids) == 11
    captures = []
    for row in additions:
        add(trial, row)
        net = row['signature'][1]
        ref, pin = {'LED_GCLK': ('TP6', '1'), 'GND': ('R5', '2')}[net]
        captures.append((ref, pin, net, row['uuid']))
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=additions))
    verify_groups(old, trial, set(), captures,
                  expected_original_copper=len(list(old.GetTracks())),
                  expected_original_groups=189, expected_opens=1)
    reference, = [zone for zone in trial.Zones()
                  if zone.GetZoneName() == 'USB lower edge reference trial']
    old_reference = next(zone for zone in old.Zones() if zone.m_Uuid == reference.m_Uuid)
    layer = reference.GetLayer()
    delta = pcb.SHAPE_POLY_SET(reference.GetFilledPolysList(layer))
    delta.BooleanXor(old_reference.GetFilledPolysList(layer))
    assert not delta.OutlineCount()
    result = path.with_name(path.stem + '-gclk-module-access.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert all(copper[uid] == row for uid, row in original.items())
    assert source.fixed_structure(result) == source.fixed_structure(path)
    ledger, _ = drc(result, expected_opens=1)
    assert not inherited - ledger
    extra, = [json.loads(row) for row in (ledger - inherited).elements()]
    assert extra['type'] == 'track_dangling' and len(extra['items']) == 1
    assert extra['items'][0]['uuid'] == plan['gclk_tip']
    print(f'{result.name}: module GCLK reaches the lower margin with the R5 ground path intact',
          flush=True)
    return result


def verify_clock_zero_open(path, inherited, add):
    recipe = source.ROOT / 'mechanical/review/clock-zero-open-study.json'
    assert source.sha(recipe) == CLOCK_ZERO_SHA
    plan = json.loads(recipe.read_text())
    assert plan['parent_study_sha256'] == GCLK_MODULE_SHA
    assert not plan['selected'] and not plan['fabrication_release_allowed']
    old = pcb.LoadBoard(str(path))
    trial = pcb.LoadBoard(str(path))
    retired = {row['uuid']: row for row in plan['retired_copper']}
    removed = [track for track in trial.GetTracks() if track.m_Uuid.AsString() in retired]
    assert len(removed) == len(retired)
    signature = source.helper()['signature']
    for track in removed:
        assert list(signature(trial, track)) == retired[track.m_Uuid.AsString()]['signature']
        trial.Remove(track)
    additions = plan['added_copper']
    ids = {row['uuid'] for row in additions}
    assert len(additions) == len(ids)
    for row in additions:
        add(trial, row)
    source.hole_audit(trial, ids)
    source.new_copper_clearance(trial, dict(poses={}, added_copper=additions))
    gclk = [next(pad.m_Uuid.AsString() for pad in trial.FindFootprintByReference(ref).Pads()
                 if pad.GetNumber() == pin) for ref, pin in (('U1', '29'), ('TP6', '1'))]
    verify_groups(old, trial, retired.keys(), [],
                  expected_original_copper=len(list(old.GetTracks())),
                  expected_original_groups=189, expected_opens=0, joins=[gclk])
    reference, = [zone for zone in trial.Zones()
                  if zone.GetZoneName() == 'USB lower edge reference trial']
    old_reference = next(zone for zone in old.Zones() if zone.m_Uuid == reference.m_Uuid)
    layer = reference.GetLayer()
    delta = pcb.SHAPE_POLY_SET(reference.GetFilledPolysList(layer))
    delta.BooleanXor(old_reference.GetFilledPolysList(layer))
    assert not delta.OutlineCount()
    result = path.with_name('clock-zero-open-114x35mm.kicad_pcb')
    for ext in source.PROFILES:
        shutil.copyfile(path.with_suffix(ext), result.with_suffix(ext))
    assert pcb.SaveBoard(str(result), trial)
    original, copper = map(source.serialized_copper, (path, result))
    assert copper.keys() - original.keys() == ids
    assert original.keys() - copper.keys() == retired.keys()
    assert all(copper[uid] == original[uid] for uid in copper.keys() & original.keys())
    assert source.fixed_structure(result) == source.fixed_structure(path)
    ledger, _ = drc(result, expected_opens=0)
    assert ledger == inherited
    selected = pcb.LoadBoard(str(source.OUTPUT.with_name('led-seen-routing-trial-114x33mm.kicad_pcb')))
    final = pcb.LoadBoard(str(result))
    original_pads, prior, _ = source.components(selected)
    final_pads, groups, attached = source.components(final)
    assert len(prior) == 195 and original_pads.keys() == final_pads.keys()
    assert all(original_pads[uid].GetNetname() == pad.GetNetname()
               for uid, pad in final_pads.items())
    nets = {pad.GetNetname() for pad in final_pads.values()}
    assert len(groups) == len(nets) == 188
    assert final.GetConnectivity().GetUnconnectedCount(False) == 0
    connected = {uid: group for group in groups for uid in group}
    assert all(group <= connected[anchor] for group, (anchor, _) in prior.items())
    assert attached == {track.m_Uuid.AsString() for track in final.GetTracks()}
    print(f'Reloaded board: {len(final_pads)} live pads, {len(groups)} groups, '
          f'{len(attached)} attached conductors, all {len(prior)} selected groups preserved', flush=True)

    inverse = pcb.LoadBoard(str(result))
    added_tracks = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in ids]
    assert len(added_tracks) == len(ids)
    for track in added_tracks:
        inverse.Remove(track)
    for row in retired.values():
        add(inverse, row)
    verify_inverse_fill(old, inverse, expected_opens=1)
    restored = result.with_name(result.stem + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(restored), inverse)
    assert source.serialized_copper(restored) == original
    assert source.fixed_structure(restored) == source.fixed_structure(path)
    print(f'{result.name}: zero opens through three refills, '
          f'{sum(ledger.values())} inherited findings and exact inverse', flush=True)


def verify_variant(parent, plan, baseline, with_captures, latch=None):
    old = pcb.LoadBoard(str(parent))
    trial = pcb.LoadBoard(str(parent))
    move_resistors(trial, plan['poses'])
    name = 'usb-front-access' if plan['poses']['R45'].get('front_side') else 'usb-paired-access'
    edge_tips = {row['track']: row for row in plan.get('connector_edge_tips', ())}
    midboard_tips = plan.get('midboard_tips', ())
    track_tips = set(midboard_tips) | edge_tips.keys()
    track_tips.update(plan.get('resistor_edge_tips', ()))
    if with_captures:
        name += '-captures'
    if midboard_tips:
        name += '-pair-midboard' if len(midboard_tips) == 2 else '-midboard'
    if edge_tips:
        name += '-connector-edge'
    if len(plan.get('resistor_edge_tips', ())) == 2:
        name += '-four-edge'
    elif plan.get('resistor_edge_tips'):
        name += '-r45-edge'
    if latch:
        name += '-with-latch'
    path = parent.with_name(name + '.kicad_pcb')
    assert pcb.SaveBoard(str(path), trial)
    expected_structure = source.fixed_structure(path)
    for ext, digest in source.PROFILES.items():
        assert source.sha(parent.with_suffix(ext)) == digest
        shutil.copyfile(parent.with_suffix(ext), path.with_suffix(ext))

    sign = source.helper()['signature']
    retired_rows = plan['retired_copper'] + (latch['retired_copper'] if latch else [])
    retired = {row['uuid']: row for row in retired_rows}
    removed = [track for track in trial.GetTracks() if track.m_Uuid.AsString() in retired]
    assert len(removed) == len(retired) == len(retired_rows) == (4 if latch else 3)
    for track in removed:
        row = retired[track.m_Uuid.AsString()]
        assert list(sign(trial, track)) == row['signature']
        trial.Remove(track)
    captures = []
    added = {}
    add = runpy.run_path(str(source.ROOT / 'tools/generate-gauge-supply-routing.py'))['add']
    optional_nets = set(plan['capture_pads'])
    optional_rows = set(plan.get('optional_rows', ()))
    capture_tips = plan.get('capture_tips', {})
    additions = plan['added_copper']
    if latch:
        optional_nets.add('LED_LAT')
        additions = additions + latch['added_copper']
    for row in additions:
        net = row['signature'][1]
        if not with_captures and (net in optional_nets or row['uuid'] in optional_rows):
            continue
        if net in plan['capture_pads'] and row['uuid'] == capture_tips[net]:
            assert row['via_type'] == (None if row['uuid'] in track_tips else 1)
            captures.append((*plan['capture_pads'][net], net, row['uuid']))
        if latch and row['uuid'] == latch['lat_inner_capture']:
            assert row['via_type'] == 1 and net == 'LED_LAT'
            captures.append(('U1', '27', net, row['uuid']))
        if row['uuid'] in edge_tips:
            tip = edge_tips[row['uuid']]
            assert row['via_type'] is None and net == tip['net']
            captures.append((tip['reference'], tip['pad'], net, row['uuid']))
        add(trial, row)
        added[row['uuid']] = row
    assert len(captures) == (len(optional_nets) + len(edge_tips) if with_captures else 0)
    source.hole_audit(trial, added)
    source.new_copper_clearance(trial, dict(poses=plan['poses'], added_copper=added.values()))
    verify_groups(old, trial, retired.keys(), captures)
    if with_captures and plan.get('edge_envelope'):
        verify_edge_envelope(trial, plan['edge_envelope'], captures)

    assert pcb.SaveBoard(str(path), trial)
    assert source.fixed_structure(path) == expected_structure
    old_copper, new_copper = map(source.serialized_copper, (parent, path))
    assert old_copper.keys() - new_copper.keys() == retired.keys()
    assert new_copper.keys() - old_copper.keys() == added.keys()
    assert all(new_copper[uid] == old_copper[uid] for uid in old_copper.keys() - retired.keys())
    ledger, findings = drc(path)
    if with_captures:
        expected = {via: 'track_dangling' if via in track_tips else 'via_dangling'
                    for _, _, _, via in captures}
        extra = [row for row in findings if len(row['items']) == 1 and
                 expected.get(row['items'][0]['uuid']) == row['type']]
        assert {row['items'][0]['uuid'] for row in extra} == expected.keys()
        assert ledger == baseline + Counter(json.dumps(row, sort_keys=True) for row in extra)
    else:
        assert ledger == baseline

    inverse = pcb.LoadBoard(str(path))
    removed_additions = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in added]
    assert len(removed_additions) == len(added)
    for track in removed_additions:
        inverse.Remove(track)
    for row in retired.values():
        add(inverse, row)
    move_resistors(inverse, plan['poses'], reverse=True)
    for ref, pose in plan['poses'].items():
        if not pose.get('front_side'):
            continue
        # A side change can normalize field angles for readability.
        original_fields = {field.m_Uuid.AsString(): field.GetTextAngle()
                           for field in old.FindFootprintByReference(ref).GetFields()}
        for field in inverse.FindFootprintByReference(ref).GetFields():
            field.SetTextAngle(original_fields[field.m_Uuid.AsString()])
    verify_inverse_fill(old, inverse)
    inverse_path = path.with_name(name + '-inverse.kicad_pcb')
    assert pcb.SaveBoard(str(inverse_path), inverse)
    assert source.serialized_copper(inverse_path) == old_copper
    assert source.fixed_structure(inverse_path) == source.fixed_structure(parent)
    print(f'{name}: three refills at four opens, exact retained groups, '
          f'{sum(ledger.values())} findings and exact inverse', flush=True)
    if with_captures and plan.get('clipped_reference'):
        verify_reference_access(path, plan, captures, add)
    if with_captures and plan.get('move_edge'):
        remaining_drc = baseline + Counter(json.dumps(row, sort_keys=True) for row in extra
                                           if row['type'] == 'via_dangling')
        verify_wider_trial(path, plan, captures, remaining_drc, add, plan['move_edge'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--include-latch', action='store_true',
                        help='Compare the USB study combined with the offset latch access')
    parser.add_argument('--front-r45', action='store_true',
                        help='Replay the alternate access with R45 on the front')
    parser.add_argument('--reference-access', action='store_true',
                        help='Check the USB reference bonds and clipped fill in memory with --four-edge')
    parser.add_argument('--wider-outline', action='store_true',
                        help='Build and verify the unselected 114 × 34 mm USB reference trial with --four-edge')
    parser.add_argument('--latch-column-detours', action='store_true',
                        help='Replay the alternate latch access and three restored LED columns')
    parser.add_argument('--latch-one-open', action='store_true',
                        help='Replay the complete latch route on the disposable 114 × 35 mm outline')
    extent = parser.add_mutually_exclusive_group()
    extent.add_argument('--dminus-midboard', action='store_true',
                        help='Extend the front-side D− access to the verified midboard endpoint')
    extent.add_argument('--usb-midboard', action='store_true',
                        help='Extend both USB data launches to their verified midboard endpoints')
    extent.add_argument('--midboard-connector', action='store_true',
                        help='Replay both midboard and both lower-edge connector approaches')
    extent.add_argument('--connector-edge', action='store_true',
                        help='Replay both verified U32 approaches to the lower edge')
    extent.add_argument('--r45-edge', action='store_true',
                        help='Replay the verified R45 and U32 approaches to the lower edge')
    extent.add_argument('--four-edge', action='store_true',
                        help='Replay all four USB approaches to the lower edge')
    args = parser.parse_args()
    if (args.reference_access or args.wider_outline) and not args.four_edge:
        parser.error('--reference-access and --wider-outline require --four-edge')
    if args.latch_column_detours and not (args.wider_outline and args.include_latch):
        parser.error('--latch-column-detours requires --wider-outline and --include-latch')
    if args.latch_one_open and not args.latch_column_detours:
        parser.error('--latch-one-open requires --latch-column-detours')
    project = source.ROOT
    folder = project / 'mechanical/review'
    both_midboard = args.usb_midboard or args.midboard_connector
    resistor_edge = args.r45_edge or args.four_edge
    connector_edge = args.connector_edge or args.midboard_connector or resistor_edge
    if args.front_r45 or args.dminus_midboard or both_midboard or connector_edge:
        study = folder / 'usb-front-r45-access-study.json'
        assert source.sha(study) == FRONT_STUDY_SHA
    else:
        study = folder / 'usb-paired-resistor-access-study.json'
        assert source.sha(study) == STUDY_SHA
    plan = json.loads(study.read_text())
    assert not plan['selected'] and not plan['fabrication_release_allowed']
    assert source.sha(folder / 'sclk-four-open-bridge-study.json') == plan['parent_study_sha256']
    capture_tips = plan.setdefault('capture_tips', {})
    for net in plan['capture_pads'].keys() - capture_tips.keys():
        launch, = [row for row in plan['added_copper'] if row['signature'][1] == net]
        capture_tips[net] = launch['uuid']
    if args.dminus_midboard or both_midboard:
        midboard_path = folder / 'usb-front-dminus-midboard-study.json'
        assert source.sha(midboard_path) == MIDBOARD_STUDY_SHA
        midboard = json.loads(midboard_path.read_text())
        assert midboard['parent_study_sha256'] == source.sha(study)
        assert not midboard['selected'] and not midboard['fabrication_release_allowed']
        plan['added_copper'] += midboard['added_copper']
        plan['midboard_tips'] = [midboard['d_minus_tip']]
        plan['capture_tips']['USB_D-'] = midboard['d_minus_tip']
    if both_midboard:
        dplus_path = folder / 'usb-front-dplus-midboard-study.json'
        assert source.sha(dplus_path) == DPLUS_MIDBOARD_STUDY_SHA
        dplus = json.loads(dplus_path.read_text())
        assert dplus['parent_study_sha256'] == MIDBOARD_STUDY_SHA
        assert not dplus['selected'] and not dplus['fabrication_release_allowed']
        plan['added_copper'] += dplus['added_copper']
        plan['midboard_tips'].append(dplus['d_plus_tip'])
        plan['capture_tips']['USB_D+'] = dplus['d_plus_tip']
    if connector_edge:
        edge_path = folder / 'usb-u32-lower-edge-access-study.json'
        assert source.sha(edge_path) == CONNECTOR_EDGE_STUDY_SHA
        edge = json.loads(edge_path.read_text())
        assert edge['parent_study_sha256'] == FRONT_STUDY_SHA
        assert not edge['selected'] and not edge['fabrication_release_allowed']
        plan['added_copper'] += edge['added_copper']
        plan['connector_edge_tips'] = edge['terminals']
    if resistor_edge:
        r45_path = folder / 'usb-r45-lower-edge-access-study.json'
        assert source.sha(r45_path) == R45_EDGE_STUDY_SHA
        r45 = json.loads(r45_path.read_text())
        assert r45['parent_study_sha256'] == CONNECTOR_EDGE_STUDY_SHA
        assert not r45['selected'] and not r45['fabrication_release_allowed']
        superseded = set(r45['superseded_launches'])
        assert {row['uuid'] for row in plan['added_copper'] if row['signature'][1] == 'USB_D-'} >= superseded
        plan['added_copper'] = [row for row in plan['added_copper'] if row['uuid'] not in superseded]
        plan['added_copper'] += r45['added_copper']
        plan['optional_rows'] = [row['uuid'] for row in r45['added_copper']]
        plan['resistor_edge_tips'] = [r45['d_minus_tip']]
        plan['capture_tips']['USB_D-'] = r45['d_minus_tip']
    if args.four_edge:
        r46_path = folder / 'usb-r46-lower-edge-access-study.json'
        assert source.sha(r46_path) == R46_EDGE_STUDY_SHA
        r46 = json.loads(r46_path.read_text())
        assert r46['parent_study_sha256'] == R45_EDGE_STUDY_SHA
        assert not r46['selected'] and not r46['fabrication_release_allowed']
        plan['added_copper'] += r46['added_copper']
        plan['optional_rows'].extend(row['uuid'] for row in r46['added_copper'])
        plan['resistor_edge_tips'].append(r46['d_plus_tip'])
        plan['capture_tips']['USB_D+'] = r46['d_plus_tip']
        envelope_path = folder / 'usb-lower-edge-single-return-envelope.json'
        assert source.sha(envelope_path) == EDGE_ENVELOPE_SHA
        envelope = json.loads(envelope_path.read_text())
        assert envelope['parent_study_sha256'] == R46_EDGE_STUDY_SHA
        plan['edge_envelope'] = envelope
        if args.reference_access or args.wider_outline:
            reference_path = folder / 'usb-lower-edge-reference-access-study.json'
            assert source.sha(reference_path) == REFERENCE_ACCESS_SHA
            reference = json.loads(reference_path.read_text())
            assert reference['parent_envelope_sha256'] == EDGE_ENVELOPE_SHA
            plan['reference_access'] = reference
            plan['clipped_reference'] = args.reference_access
    latch = None
    if args.include_latch:
        latch_path = folder / 'latch-offset-inner-access-study.json'
        assert source.sha(latch_path) == 'd456692946133f7a9a7716408238360461e514e54c65bed4d747bbee8e9b16f4'
        latch = json.loads(latch_path.read_text())
        assert latch['parent_study_sha256'] == plan['parent_study_sha256']
        assert not latch['selected'] and not latch['fabrication_release_allowed']
    bridge = runpy.run_path(str(project / 'tools/check-restored-column-routing.py'))
    if args.wider_outline:
        plan['move_edge'] = bridge['move_lower_edge']
        plan['latch_column_detours'] = args.latch_column_detours
        plan['latch_one_open'] = args.latch_one_open
    bridge['verify_bridge_study'](
        source.OUTPUT.with_name('led-seen-routing-trial-114x33mm.kicad_pcb'), include_sclk=True)
    parent = project / 'hardware/coupon/rev-a/build/th1-bridge-replay/sclk-four-open-trial.kicad_pcb'
    baseline, _ = drc(parent)
    assert sum(baseline.values()) == 104
    verify_variant(parent, plan, baseline, with_captures=False, latch=latch)
    verify_variant(parent, plan, baseline, with_captures=True, latch=latch)


if __name__ == '__main__':
    main()
