#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independently reconstruct the column routing trial in memory."""
import runpy
import pcbnew as pcb
import routing_heartbeat as source

def main():
    checks = runpy.run_path(str(source.ROOT / 'tools/check-restored-column-routing-plan.py'))
    plan = checks['load_plan']()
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
    assert access['full_captures'](trial, added, expected=18) == 18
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
        assert attached == items.keys() and len(items) == 20378
        assert trial.GetConnectivity().GetUnconnectedCount(False) == len(current) - 188 == 9
        for name, count in [('COL_05_B', 17), ('ROW_SEL_00', 3), ('MODE_BOOT_N', 6)]:
            members = {uid for uid, pad in current_pads.items() if pad.GetNetname() == name}
            assert len(members) == count and lookup[next(iter(members))][0] == members
        source.original_via_faces(trial)
        source.ground_faces(trial)
    assert source.sha(source.OUTPUT) == source.BOARD_SHA
    for suffix, digest in source.PROFILES.items():
        assert source.sha(source.OUTPUT.with_suffix(suffix)) == digest
    print('Restored column: three nine-open refills with every original pad group and 20242 retained conductors')

if __name__ == '__main__':
    main()
