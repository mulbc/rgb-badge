#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Keep a reproducible rejected partial restoration separate from selection."""
import json,math
from collections import Counter
import routing_heartbeat as s
p=s.ROOT/'mechanical/review/clear-ground-restoration-plan.json';assert s.sha(p)=='0ed820bb978069017cb9d8b14fe22743dc7270b24fe95e6a3640c030b6f53cce'
d=json.loads(p.read_text());assert d['source_sha256']==s.BOARD_SHA==s.sha(s.OUTPUT)
assert d['selected'] is d['complete_restoration'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['poses']=={} and d['retired_copper']==[] and d['profiles']==s.PROFILES
assert d['native_opens']==d['physical_opens']==9 and d['source_groups']==197 and d['retained_original_copper']==20245
assert d['expected_split']=={'net':'+3V3_USB','lost_pads':26,'lost_original_copper':191}
rows=d['added_copper'];assert len(rows)==len({r['uuid'] for r in rows})==281
assert Counter(r['via_type'] for r in rows)=={None:253,1:19,3:9}
assert Counter(r['signature'][1] for r in rows)=={'DISPLAY_CLEAR_OK':239,'+BAT_PROTECTED_DRAFT':19,'GND':23}
assert not ({r['uuid'] for r in rows}&s.serialized_copper(s.OUTPUT).keys())
for row in rows:
 v=row['signature']
 if row['via_type'] is None:assert v[0]=='track' and v[7]==200000 and v[2:4]!=v[4:6]
 elif row['via_type']==1:assert v[0]=='via' and v[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and v[6:]==[300000,100000]
 else:assert row['via_type']==3 and v[4:]==['In2.Cu','In3.Cu',500000,300000]
for net,length,ceiling in [('DISPLAY_CLEAR_OK',143.05691918570653,180),('+BAT_PROTECTED_DRAFT',20.070738148954362,30),('GND',6.5478984660588955,45)]:
 actual=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None and r['signature'][1]==net)/1e6;assert abs(actual-length)<1e-8 and actual<=ceiling
parent=s.ROOT/'mechanical/review/clear-coupled-restoration-input-plan.json';assert s.sha(parent)=='aa25ce2537d248c18f42f5fcc775b76d23cd22a9c258bac966b70a7d0b4523ac'
base=json.loads(parent.read_text());assert base['source_sha256']==s.BOARD_SHA and base['selected'] is base['fabrication_release_allowed'] is False
assert len(base['added_copper'])==258 and not (Counter(json.dumps([r['signature'],r['via_type']]) for r in base['added_copper'])-Counter(json.dumps([r['signature'],r['via_type']]) for r in rows))
contract=json.loads((s.ROOT/'mechanical/review/coupon-canonical-net-contract.json').read_text())['components']
assert d['source_port']==['U50','2'] and d['target_port']==['U49','2']
for ref,pin in [d['source_port'],d['target_port']]:assert contract[ref]['pins'][pin]['native_net']=='DISPLAY_CLEAR_OK'
p=s.ROOT/'mechanical/review/clear-ground-restoration-checkpoint.json';assert s.sha(p)=='08037748558246a9e457904faa7a767c53bb85713fd941c6d8ee04302c53371d';audit=json.loads(p.read_text());assert audit['source_sha256']==s.BOARD_SHA and audit['plan_sha256']==s.sha(s.ROOT/'mechanical/review/clear-ground-restoration-plan.json')
assert audit['selected'] is audit['complete_restoration'] is audit['pcb_written'] is audit['fabrication_release_allowed'] is False
assert audit['full_designed_captures']==28 and audit['fixed_parts']==483 and audit['current_copper_items']==20526
assert audit['source_profiles_unchanged'] is audit['source_copper_ledger_unchanged'] is True
assert len(audit['refills'])==3
for r in audit['refills']:
 assert r==dict(native_opens=9,physical_opens=9,prior_groups_preserved=196,retained_original_copper=20245,orphan_copper=0,expected_original_usb_split=[d['expected_split']])
print('Partial ground restoration: exact281 additions/28 captures,three9-open refills;explicit rejected USB split,196/197 original groups;selected source remains unchanged')
