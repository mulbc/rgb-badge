#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the frozen additive row-zero bridge; this does not select a successor."""
import json,math
from collections import Counter
import routing_heartbeat as source
plan=source.ROOT/'mechanical/review/row-zero-access-plan.json'
assert source.sha(plan)=='b2f2fcc51e90b7a4717a3405869eb1a483efb135ee322c7f3584488f3d126d81'
d=json.loads(plan.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['fabrication_release_allowed'] is d['complete_signal_join'] is False
assert d['poses']=={} and d['retired_copper']==[] and d['profiles']==source.PROFILES
rows=d['added_copper'];ids={r['uuid'] for r in rows}
assert len(rows)==len(ids)==7 and Counter(r['via_type'] for r in rows)=={None:6,1:1}
assert not ids & source.serialized_copper(source.OUTPUT).keys()
for row in rows:
 s=row['signature'];assert s[1]=='ROW_SEL_00'
 if row['via_type'] is None:assert s[0]=='track' and s[6] in ('In1.Cu','In2.Cu') and s[7]==200000 and s[2:4]!=s[4:6]
 else:assert s[0]=='via' and s[4:]==['In1.Cu','In2.Cu',300000,100000]
length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
assert abs(length-d['conductor_mm'])<1e-9 and length<8
assert d['old_leaf_present']=='987a9505-c355-5306-a183-4fa4d5ec0b07'
faults=set(d['new_only_fault_rejections']);masked=set(d['masked_single_item_controls'])
assert len(faults)==5 and len(masked)==2 and faults.isdisjoint(masked) and faults|masked==ids
assert next(r['uuid'] for r in rows if r['via_type']==1) in faults
assert len(d['paired_fault_rejections'])==2 and all(len(set(pair))==2 and set(pair)<=ids for pair in d['paired_fault_rejections'])
contract=json.loads((source.ROOT/'mechanical/review/coupon-canonical-net-contract.json').read_text())['components']
for ref,pin in [('U2','11'),('Q17','1'),('R22','1')]:assert contract[ref]['pins'][pin]['native_net']=='ROW_SEL_00'
checkpoint=source.ROOT/'mechanical/review/row-zero-access-checkpoint.json'
assert source.sha(checkpoint)=='5da33ba4559e703295c5f6147cf097540faf766ba19645f1bdab2cd68d24c5c7'
a=json.loads(checkpoint.read_text());assert a['plan_sha256']==source.sha(plan) and a['source_sha256']==source.BOARD_SHA
assert a['status']=='PASS_ADDITIVE_CAD_ONLY' and a['selected'] is a['fabrication_release_allowed'] is False
assert a['native_opens']==a['physical_opens']==9 and a['original_groups']==197 and a['original_copper']==20245
assert a['fixed_parts']==483 and a['full_captures']==1 and a['intrinsic_findings']==104
assert a['inverse_hashes']==[source.BOARD_SHA]*3 and a['stable_hashes']==[a['board_sha256']]*3
assert set(a['new_only_fault_rejections'])==faults and set(a['masked_single_item_controls'])==masked and a['paired_fault_rejections']==d['paired_fault_rejections']
assert a['original_contacts']==d['original_contacts'] and a['native_visual_panels']==4
assert len(a['independent_replays'])==2 and all(r['hashes']==a['stable_hashes'] and r['source_sha256']==source.BOARD_SHA and r['plan_sha256']==source.sha(plan) for r in a['independent_replays'])
for u in (d['source_junction_copper'],d['target_junction_copper']):assert any(r['source_uuid']==u for r in a['original_contacts'])
print('Row-zero bridge: exact7-item additive alternative,197 groups/20245 original Cu,9 opens; no selected successor')
