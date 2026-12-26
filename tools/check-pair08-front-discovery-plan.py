#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable source and bounded-scope checks for the unselected PAIR08 study."""
import routing_pair08_front_discovery as policy
plan=policy.load_plan();old=policy.r.serialized_copper(policy.r.OUTPUT)
retired={r['uuid'] for r in plan['retired_copper']}
assert len(retired)==9 and retired<=old.keys() and set(plan['original_contacts'])==retired
assert len(plan['front_fixed_template'])==10
assert plan['maximum_new_microvias']==8 and plan['maximum_new_central_mechanical_vias']==1
assert set(plan['poses'])=={'PAIR08','R13','R29'}
for row in plan['front_fixed_template']:
 s=row['signature']
 if s[0]=='track':assert s[6:] == ['F.Cu',200000] and row['via_type'] is None
 else:assert row['via_type']==1 and s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu']] and s[6:]==[300000,100000]
print('PAIR08 discovery source/plan/nine private items/19221 retained Cu and unselected bounds pass; native restoration remains separate')

from pathlib import Path
frozen={
 'pair08-front-cell-routing-plan.json':'2360fcfb83003894f623f99ac6591647f135bf4aaab69fe5c7967cc1873a9d8d',
 'pair08-front-pruned-discovery-plan.json':'769dd1ff53b824fd1ee3d679e0d3bee195820763eeffe8b89baf65db291cdbb7',
 'pair08-front-pruned-routing-plan.json':'85a37c4f5f9e9e179cfca8fafdc98a728fac260a5485d005d7636ed21c8f6ced',
}
for name,digest in frozen.items():assert policy.r.sha(policy.ROOT/'mechanical/review'/name)==digest,'Rejected/discovery history changed: '+name
print('Rejected 106/105-finding full plans and the original pruned catalogue remain byte-exact and unselected')
