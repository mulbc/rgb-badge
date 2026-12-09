#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Keep failed nine-open studies distinct from selected routing progress."""
import json
from collections import Counter
import routing_heartbeat as source
path=source.ROOT/'mechanical/review/fixed-routing-discovery-9.json';assert source.sha(path)=='21ae7ea6619a8ea85206d4813936ad0fe24d09b8cb21f9dc0b1712d06bedaa75'
d=json.loads(path.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['native_opens']==d['physical_opens']==9 and d['source_groups']==197 and d['attached_source_copper']==20245 and d['exact_parts']==483
rows={r['name']:r for r in d['signal_studies']};assert len(rows)==8
for r in rows.values():
 assert r['source_sha256']==source.BOARD_SHA and r['native_opens']==r['physical_opens']==9 and r['source_groups']==197
 assert r['attached_source_copper_lost']==r['orphan_copper']==r['added_copper_count']==0
 assert r['selected'] is r['pcb_written'] is r['fabrication_release_allowed'] is r['complete_restoration'] is False
 assert all(not v['routed'] for v in r['routes'])
for name in ['clear-front','clear-front-reverse','clear-in3-reverse','seen-front']:assert rows[name]['routes'][0]['search_outcome']=='node_bound' and rows[name]['routes'][0]['expanded_nodes']==2000001
for name,count in [('seen-front-reverse',263),('clear-closed-front',170),('clear-south-near',279)]:
 r=rows[name]['routes'][0];assert r['search_outcome']=='existing_pad_cluster_split_after_zone_refill' and r['rejected_added_copper']==count and r['rejected_source_pad_splits']
controls=d['unchanged_source_controls'];assert len(controls)==6 and Counter(r['mode'] for r in controls)=={'file_order':3,'producer_order':3}
for r in controls:
 assert r['native_opens']==r['physical_opens']==9 and r['split_source_groups']==r['lost_source_copper']==r['orphan_copper']==[]
 assert len(r['zone_xor'])==9 and all(z['outlines']==0 and z['area']==0 for z in r['zone_xor'])
a,z=d['endpoint_controls'];assert a['name']=='source-only' and a['lost']==[{'net':'+BAT_PROTECTED_DRAFT','lost_pads':4,'lost_cu':20}] and a['native_opens']==a['physical_opens']==10
assert z['name']=='target-only' and z['lost']==[] and z['native_opens']==z['physical_opens']==9
for r,refills in zip(d['access_offset_controls'],[20,15]):
 assert r['found'] is None and r['stats']['poses']==2345 and r['stats']['native_refills']==refills
 assert len(r['native_samples'])==refills and all(q['lost']==a['lost'] for q in r['native_samples'])
p=source.ROOT/'mechanical/review/clear-front-endpoint-input-plan.json';assert source.sha(p)==d['endpoint_input_plan_sha256']=='6035afba44e9afd1c6f4f09b75d3ebd2db113aa64f5e316591cb98ca8ea30875'
plan=json.loads(p.read_text());assert plan['source_sha256']==source.BOARD_SHA and plan['selected'] is plan['fabrication_release_allowed'] is False
assert len(plan['added_copper'])==13 and Counter(r['via_type'] for r in plan['added_copper'])=={None:6,1:6,3:1}
assert all(r['signature'][1]=='DISPLAY_CLEAR_OK' for r in plan['added_copper'])
assert plan['front_caps']==[['F.Cu',13250000,2200000],['F.Cu',103400000,20500000]]
print('Nine-open continuation: eight failed/bounded signal studies,54 empty source zone XORs and strict rejected endpoint controls; selected board remains9 opens')
