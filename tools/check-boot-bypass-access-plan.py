#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the frozen additive boot bypass; this does not select a successor."""
import json,math
from collections import Counter
import routing_heartbeat as source
plan=source.ROOT/'mechanical/review/boot-bypass-access-plan.json'
assert source.sha(plan)=='1bac3bed68d81dbfe19fe4210dbbf7ac922721ca33e9403ddc6f0724d4c83cee'
d=json.loads(plan.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['fabrication_release_allowed'] is d['complete_signal_join'] is False
assert d['poses']=={} and d['retired_copper']==[] and d['profiles']==source.PROFILES
rows=d['added_copper'];ids={r['uuid'] for r in rows}
assert len(rows)==len(ids)==7 and Counter(r['via_type'] for r in rows)=={None:5,1:2}
assert not ids & source.serialized_copper(source.OUTPUT).keys()
for row in rows:
 s=row['signature'];assert s[1]=='MODE_BOOT_N'
 if row['via_type'] is None:assert s[0]=='track' and s[6] in ('In3.Cu','In4.Cu') and s[7]==200000 and s[2:4]!=s[4:6]
 else:assert s[0]=='via' and s[4:]==['In3.Cu','In4.Cu',300000,100000]
length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
assert abs(length-d['conductor_mm'])<1e-9 and length<8
assert set(d['new_only_fault_rejections'])==ids
assert d['old_leaf_present']=='c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad'
checkpoint=source.ROOT/'mechanical/review/boot-bypass-access-checkpoint.json'
assert source.sha(checkpoint)=='980fc6131a65dc86803fdd48abbeb5b066a8970a4274fe15b4d10351252e4677'
a=json.loads(checkpoint.read_text())
assert a['plan_sha256']==source.sha(plan) and a['source_sha256']==source.BOARD_SHA
assert a['status']=='PASS_ADDITIVE_CAD_ONLY' and a['selected'] is a['fabrication_release_allowed'] is False
assert a['native_opens']==a['physical_opens']==9 and a['original_groups']==197 and a['original_copper']==20245
assert a['fixed_parts']==483 and a['full_captures']==2 and a['intrinsic_findings']==104
assert a['inverse_hashes']==[source.BOARD_SHA]*3 and a['stable_hashes']==[a['board_sha256']]*3
assert set(a['new_only_fault_rejections'])==ids and a['original_contacts']==d['original_contacts']
for u in (d['source_junction_copper'],d['target_junction_copper']):assert any(r['source_uuid']==u for r in a['original_contacts'])
print('Boot bypass: frozen seven-item additive alternative,197 groups/20245 original Cu,9 opens; no selected successor')
