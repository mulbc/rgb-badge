#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Freeze a real source-preserving endpoint recipe without claiming a join."""
import json,math
from collections import Counter
import routing_heartbeat as source
p=source.ROOT/'mechanical/review/clear-front-access-plan.json';assert source.sha(p)=='4dc8c81c5965db1ec73a8ad1dd52f14d19f089d6b966077b17efc2d12ebfe77e'
d=json.loads(p.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['fabrication_release_allowed'] is d['complete_signal_join'] is False
assert d['poses']=={} and d['retired_copper']==[] and d['native_opens']==d['physical_opens']==9
assert d['source_groups']==197 and d['retained_attached_source_copper']==20245 and d['orphan_copper']==0
rows=d['added_copper'];assert len(rows)==len({r['uuid'] for r in rows})==32 and Counter(r['via_type'] for r in rows)=={None:16,1:13,3:3}
assert Counter(r['signature'][1] for r in rows)=={'DISPLAY_CLEAR_OK':13,'+BAT_PROTECTED_DRAFT':19}
assert not ({r['uuid'] for r in rows}&source.serialized_copper(source.OUTPUT).keys())
for row in rows:
 s=row['signature']
 if row['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[2:4]!=s[4:6]
 elif row['via_type']==1:assert s[0]=='via' and s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
 else:assert row['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]
battery=[r for r in rows if r['signature'][1]=='+BAT_PROTECTED_DRAFT'];length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in battery if r['via_type'] is None)/1e6
assert abs(length-d['battery_conductor_mm'])<1e-9 and length<=30
assert sum(r['via_type']==1 for r in battery)==7 and sum(r['via_type']==3 for r in battery)==2
assert d['front_caps']==[['F.Cu',13250000,2200000],['F.Cu',103400000,20500000]]
assert d['source_port']==['U50','2'] and d['target_port']==['U49','2']
contract=json.loads((source.ROOT/'mechanical/review/coupon-canonical-net-contract.json').read_text())['components']
for ref,pin in [d['source_port'],d['target_port']]:assert contract[ref]['pins'][pin]['native_net']=='DISPLAY_CLEAR_OK'
p=source.ROOT/'mechanical/review/clear-front-access-checkpoint.json';assert source.sha(p)=='ddf3aaa949692e01884dcb79a7e891dc6653da9fe17e303337e423f82aebf368'
audit=json.loads(p.read_text());assert audit['plan_sha256']==source.sha(source.ROOT/'mechanical/review/clear-front-access-plan.json') and audit['source_sha256']==source.BOARD_SHA
assert audit['selected'] is audit['complete_signal_join'] is audit['pcb_written'] is audit['fabrication_release_allowed'] is False
assert audit['full_designed_captures']==16 and audit['fixed_parts']==483 and audit['current_copper_items']==20277
assert audit['source_profiles_unchanged'] is audit['source_copper_ledger_unchanged'] is True
assert len(audit['refills'])==3 and all(r=={'native_opens':9,'physical_opens':9,'prior_groups_preserved':197,'retained_original_copper':20245,'orphan_copper':0} for r in audit['refills'])
assert any(r['pad']==d['source_port'] for r in audit['original_contacts']) and any(d['target_port'] in r['source_group_pads'] for r in audit['original_contacts'])
print('Clear endpoints: exact32-item source-preserving RAM recipe, bounded battery return, unchanged rules and9 opens; incomplete signal, no selected successor or fabrication')
