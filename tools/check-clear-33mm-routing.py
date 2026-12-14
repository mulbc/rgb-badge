#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the 33 mm clear-signal routing checkpoint and test its inverse."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import subprocess

import pcbnew as pcb
import routing_heartbeat as source
from routing_inverse_order import producer_order, reorder

BUILD = source.ROOT / 'hardware/coupon/rev-a/build/clear-33mm-routing'
BOARD = source.OUTPUT.with_name('led-clear-routing-trial-114x33mm.kicad_pcb')
SEEN_BOARD = BOARD.with_name('led-seen-routing-trial-114x33mm.kicad_pcb')
CLI = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'


def drc(path, plan):
    report_path = path.with_suffix('.drc.json')
    subprocess.run([CLI, 'pcb', 'drc', '--format', 'json', '--output',
                    str(report_path), str(path)], check=True)
    report = json.loads(report_path.read_text())
    findings = sorted(json.dumps(item, sort_keys=True) for item in report['violations'])
    assert len(findings) == 104 and len(report['unconnected_items']) == plan['native_opens']
    assert sha256(('\n'.join(findings)+'\n').encode()).hexdigest() == plan['drc_finding_ledger_sha256']


def audit_inverse(replay, parent, plan, restore_outline, insertion_order):
    inverse = pcb.LoadBoard(str(replay))
    original = pcb.LoadBoard(str(parent))
    added = {row['uuid'] for row in plan['added_copper']}
    detached = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in added]
    assert len(detached) == len(added)
    for track in detached:
        inverse.Remove(track)
    if restore_outline is not None:
        restore_outline(inverse, 33000000, 32500000)
    assert {track.m_Uuid.AsString() for track in inverse.GetTracks()} == {
        track.m_Uuid.AsString() for track in original.GetTracks()
    }
    inverse_path = BUILD / f'inverse-{replay.name}'
    order = [track.m_Uuid.AsString() for track in original.GetTracks()]
    assert pcb.SaveBoard(str(inverse_path), inverse)
    ordered, _ = reorder(inverse_path.read_text(), insertion_order)
    inverse_path.write_text(ordered)
    for extension in source.PROFILES:
        shutil.copyfile(parent.with_suffix(extension), inverse_path.with_suffix(extension))
    inverse = pcb.LoadBoard(str(inverse_path))
    original_zones = {zone.m_Uuid.AsString(): zone for zone in original.Zones()}
    restored_zones = {zone.m_Uuid.AsString(): zone for zone in inverse.Zones()}
    assert restored_zones.keys() == original_zones.keys()
    for _ in range(3):
        pcb.ZONE_FILLER(inverse).Fill(inverse.Zones())
        inverse.BuildConnectivity()
        assert inverse.GetConnectivity().GetUnconnectedCount(False) == plan['native_opens'] + 1
        for uid, zone in original_zones.items():
            layer = zone.GetLayer()
            delta = pcb.SHAPE_POLY_SET(zone.GetFilledPolysList(layer))
            delta.BooleanXor(restored_zones[uid].GetFilledPolysList(layer))
            assert delta.OutlineCount() == 0, uid
    assert pcb.SaveBoard(str(inverse_path), inverse)
    ordered, _ = reorder(inverse_path.read_text(), order)
    inverse_path.write_text(ordered)
    assert source.serialized_copper(inverse_path) == source.serialized_copper(parent)
    assert source.fixed_structure(inverse_path) == source.fixed_structure(parent)
    return source.sha(inverse_path) == source.sha(parent)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay-only', action='store_true',
                        help='Generate and audit a replay in the ignored build directory')
    parser.add_argument('--seen', action='store_true', help='Verify the seven-open heartbeat checkpoint')
    args = parser.parse_args()
    checks = runpy.run_path(str(source.ROOT / 'tools/check-restored-column-routing.py'))
    clear_plan = checks['load_wider_clear_study']()
    if args.seen:
        plan_path = source.ROOT / 'mechanical/review/seen-33mm-routing-plan.json'
        assert source.sha(plan_path) == 'e925864569d719bbe7d58fc8e032d0363361de7729444555aae17e5f5c209113'
        plan = json.loads(plan_path.read_text())
        parent, board = BOARD, SEEN_BOARD
        restore_outline = None
        producer = pcb.LoadBoard(str(source.OUTPUT))
        add = runpy.run_path(str(source.ROOT / 'tools/generate-gauge-supply-routing.py'))['add']
        for row in clear_plan['added_copper']:
            add(producer, row)
        insertion_order = [track.m_Uuid.AsString() for track in producer.GetTracks()]
    else:
        plan, parent, board = clear_plan, source.OUTPUT, BOARD
        restore_outline = checks['move_lower_edge']
        insertion_order = producer_order(source)
    trial = checks['verify'](plan, capture_count=plan['full_captures'], parent=parent)
    BUILD.mkdir(parents=True, exist_ok=True)
    table = source.ROOT / 'hardware/coupon/rev-a/footprints/rgb-badge-coupon.pretty'
    (BUILD / 'fp-lib-table').write_text(
        f'(fp_lib_table (lib (name "rgb-badge-coupon")(type "KiCad")(uri "{table}")(options "")(descr "Local source")))\n')
    replay = BUILD / board.name
    assert pcb.SaveBoard(str(replay), trial)
    for extension, digest in source.PROFILES.items():
        profile = parent.with_suffix(extension)
        assert source.sha(profile) == digest
        shutil.copyfile(profile, replay.with_suffix(extension))
        if not args.replay_only:
            assert source.sha(board.with_suffix(extension)) == digest
    if not args.replay_only:
        assert replay.read_bytes() == board.read_bytes()
    drc(replay, plan)
    inverse_byte_exact = audit_inverse(replay, parent, plan, restore_outline, insertion_order)
    print(f"33 mm replay {source.sha(replay)} has exact 104 DRC findings and {plan['native_opens']} opens")
    print(f'Three inverse refills restore all original zones, copper and structure. Byte exact: {inverse_byte_exact}')


if __name__ == '__main__':
    main()
