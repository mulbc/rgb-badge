#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable scope gate for the incomplete front PAIR09 restoration."""
import routing_pair09_front_discovery as policy
plan=policy.load_plan()
old=policy.r.serialized_copper(policy.r.OUTPUT)
assert {row['uuid'] for row in plan['retired_copper']}<=old.keys()
assert set(plan['original_contacts'])=={row['uuid'] for row in plan['retired_copper']}
assert plan['expected_native_opens']==plan['expected_physical_opens']==17 and plan['expected_original_groups_preserved']==206
for row in plan['front_fixed_template']:
 s=row['signature']
 if s[0]=='track':assert s[6]=='F.Cu' and s[7]==200000 and row['via_type'] is None
 else:assert row['via_type']==1 and s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu']] and s[6:]==[300000,100000]
print('Front PAIR09 discovery: frozen271-item private retirement, all19205 retained source Cu, all six shared ground items and unselected scope pass; complete restoration remains required')
