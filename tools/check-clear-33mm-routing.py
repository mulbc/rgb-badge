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
CLI = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'


def drc(path, plan):
    report_path = path.with_suffix('.drc.json')
    subprocess.run([CLI, 'pcb', 'drc', '--format', 'json', '--output',
                    str(report_path), str(path)], check=True)
    report = json.loads(report_path.read_text())
    findings = sorted(json.dumps(item, sort_keys=True) for item in report['violations'])
    assert len(findings) == 104 and len(report['unconnected_items']) == 8
    assert sha256(('\n'.join(findings)+'\n').encode()).hexdigest() == plan['drc_finding_ledger_sha256']


def audit_inverse(replay, plan, move_lower_edge):
    inverse = pcb.LoadBoard(str(replay))
    original = pcb.LoadBoard(str(source.OUTPUT))
    added = {row['uuid'] for row in plan['added_copper']}
    detached = [track for track in inverse.GetTracks() if track.m_Uuid.AsString() in added]
    assert len(detached) == len(added)
    for track in detached:
        inverse.Remove(track)
    move_lower_edge(inverse, 33000000, 32500000)
    assert {track.m_Uuid.AsString() for track in inverse.GetTracks()} == {
        track.m_Uuid.AsString() for track in original.GetTracks()
    }
    inverse_path = BUILD / 'inverse.kicad_pcb'
    order = [track.m_Uuid.AsString() for track in original.GetTracks()]
    assert pcb.SaveBoard(str(inverse_path), inverse)
    ordered, _ = reorder(inverse_path.read_text(), producer_order(source))
    inverse_path.write_text(ordered)
    for extension in source.PROFILES:
        shutil.copyfile(source.OUTPUT.with_suffix(extension), inverse_path.with_suffix(extension))
    inverse = pcb.LoadBoard(str(inverse_path))
    original_zones = {zone.m_Uuid.AsString(): zone for zone in original.Zones()}
    restored_zones = {zone.m_Uuid.AsString(): zone for zone in inverse.Zones()}
    assert restored_zones.keys() == original_zones.keys()
    for _ in range(3):
        pcb.ZONE_FILLER(inverse).Fill(inverse.Zones())
        inverse.BuildConnectivity()
        assert inverse.GetConnectivity().GetUnconnectedCount(False) == 9
        for uid, zone in original_zones.items():
            layer = zone.GetLayer()
            delta = pcb.SHAPE_POLY_SET(zone.GetFilledPolysList(layer))
            delta.BooleanXor(restored_zones[uid].GetFilledPolysList(layer))
            assert delta.OutlineCount() == 0, uid
    assert pcb.SaveBoard(str(inverse_path), inverse)
    ordered, _ = reorder(inverse_path.read_text(), order)
    inverse_path.write_text(ordered)
    assert source.serialized_copper(inverse_path) == source.serialized_copper(source.OUTPUT)
    assert source.fixed_structure(inverse_path) == source.fixed_structure(source.OUTPUT)
    return source.sha(inverse_path) == source.BOARD_SHA


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay-only', action='store_true',
                        help='Generate and audit a replay in the ignored build directory')
    args = parser.parse_args()
    checks = runpy.run_path(str(source.ROOT / 'tools/check-restored-column-routing.py'))
    plan = checks['load_wider_clear_study']()
    trial = checks['verify'](plan, capture_count=28)
    BUILD.mkdir(parents=True, exist_ok=True)
    table = source.ROOT / 'hardware/coupon/rev-a/footprints/rgb-badge-coupon.pretty'
    (BUILD / 'fp-lib-table').write_text(
        f'(fp_lib_table (lib (name "rgb-badge-coupon")(type "KiCad")(uri "{table}")(options "")(descr "Local source")))\n')
    replay = BUILD / BOARD.name
    assert pcb.SaveBoard(str(replay), trial)
    for extension, digest in source.PROFILES.items():
        profile = source.OUTPUT.with_suffix(extension)
        assert source.sha(profile) == digest
        shutil.copyfile(profile, replay.with_suffix(extension))
        if not args.replay_only:
            assert source.sha(BOARD.with_suffix(extension)) == digest
    if not args.replay_only:
        assert replay.read_bytes() == BOARD.read_bytes()
    drc(replay, plan)
    inverse_byte_exact = audit_inverse(replay, plan, checks['move_lower_edge'])
    print(f'33 mm replay {source.sha(replay)} has exact 104 DRC findings and eight opens')
    print(f'Three inverse refills restore all original zones, copper and structure. Byte exact: {inverse_byte_exact}')


if __name__ == '__main__':
    main()
