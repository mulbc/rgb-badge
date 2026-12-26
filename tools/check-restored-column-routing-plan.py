#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the exact column restoration input used for latch routing."""
import json
from collections import Counter
import routing_heartbeat as source

PLAN = source.ROOT / 'mechanical/review/restored-column-routing-plan.json'
DIGEST = '740e3b414fce1b3f413ab41f89355379e49398535e7106398b448ad5ddb93e8e'
RETIRED = {
    'b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee',
    'c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad',
    '987a9505-c355-5306-a183-4fa4d5ec0b07',
}

def load_plan():
    assert source.sha(PLAN) == DIGEST
    plan = json.loads(PLAN.read_text())
    assert plan['source_sha256'] == source.sha(source.OUTPUT) == source.BOARD_SHA
    assert plan['profiles'] == source.PROFILES and plan['poses'] == {}
    assert plan['complete_restoration'] is True
    assert plan['selected'] is plan['complete_signal_join'] is plan['pcb_written'] is plan['fabrication_release_allowed'] is False
    assert plan['native_opens'] == plan['physical_opens'] == 9
    assert plan['original_groups'] == 197 and plan['retained_original_copper'] == 20242
    rows = plan['added_copper']
    added = {row['uuid'] for row in rows}
    original = source.serialized_copper(source.OUTPUT)
    assert len(rows) == len(added) == 136 and not added & original.keys()
    assert Counter(row['via_type'] for row in rows) == {None: 118, 1: 14, 3: 4}
    assert {row['uuid'] for row in plan['retired_copper']} == RETIRED <= original.keys()
    assert all(row['via_type'] is None for row in plan['retired_copper'])
    assert 0 < plan['column_mm'] < 30 and plan['current_copper_items'] == 20378
    return plan

if __name__ == '__main__':
    load_plan()
    print('Restored column input: 136 additions, three named replacements, latch remains open')
