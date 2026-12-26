#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen source/contact and unselected discovery history checks."""
import json
from decimal import Decimal
import routing_pair04_front_cell as policy
FROZEN={'pair04-front-cell-discovery-plan.json': 'c5295f9c17c21e199602f167d883624fbe148dfe200f753f938cdff9adb648ca', 'pair04-front-dual-row-discovery-plan.json': 'cfd1fa7633d4ee27be54a3e9a98c9e8fa804efe3661f15584f37b3c1aa3e57c0', 'pair04-front-inner-selector-discovery-plan.json': '6e61c180d708fa5b85ff03ffe6992255af8c79c2e4e37d7c7a7826ec4179b314', 'pair04-front-lower-selector-discovery-plan.json': '85e8d019749daa2fe371f67c63cc3ac1cccf04d43fed6d0dfa0972497e9314dd', 'pair04-front-power-capture-discovery-plan.json': 'fb517f8bfae900733a901862162a071cd945b68e654d82bb322328c57c0b65a8', 'pair04-front-row-port-discovery-plan.json': 'da865d2cb08d66cfb3d95b6ce684613b3c0796f8e475922b8b9f876b80b53ab2', 'pair04-front-selector-surface-discovery-plan.json': 'ca8c6766702f1d9b52f4d69e59f0f0d55ec05b01799412b5fa8c80d11b9276f7', 'r9-bottom-gate-discovery-plan.json': '181a6d1a44f3e9032c430f2411bc29eddedb395794dea3f89e031016665d33bb'}
raw=policy.serialized_copper(policy.PARENT)
for name,digest in FROZEN.items():
 path=policy.ROOT/'mechanical/review'/name;assert policy.sha(path)==digest,'Frozen discovery changed: '+name
 p=json.loads(path.read_text());assert p['source_sha256']==policy.PARENT_SHA
 assert p['selected'] is p['pcb_written'] is p['fabrication_release_allowed'] is False
 retired={r['uuid'] for r in p['retired_copper']};assert len(retired)==len(p['retired_copper']) and set(p['original_contacts'])==retired and retired<=raw.keys()
 for r in p['retired_copper']:
  n=raw[r['uuid']];a={v[0]:v[1:] for v in n if isinstance(v,list)};iu=lambda v:int(Decimal(v)*1000000)
  sig=['track',a['net'][0],*map(iu,a['start']),*map(iu,a['end']),a['layer'][0],iu(a['width'][0])] if n[0]=='segment' else ['via',a['net'][0],*map(iu,a['at']),*a['layers'],iu(a['size'][0]),iu(a['drill'][0])]
  assert sig==r['signature'] and (None if n[0]=='segment' else 1 if n[1]=='micro' else 3 if n[1]=='buried' else 4)==r['via_type']
 assert not any(r['signature'][1]=='GND' for r in p['retired_copper'])
print(str(len(FROZEN))+' frozen unselected PAIR04/R9 discovery plans and exact original retired-Cu ledgers pass; full source/native qualification remains separate')
