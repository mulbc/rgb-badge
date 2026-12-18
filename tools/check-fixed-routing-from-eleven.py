#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reject incomplete eleven-open follow-ups as routing progress."""
import json,math
from pathlib import Path
from collections import Counter
import routing_vbus_sense as source
p=source.ROOT/'mechanical/review/fixed-routing-discovery-11.json'
assert source.sha(p)=='41b4dfe7efde67c08b3cf6a582b8e25636581cebed992401cdb2a2c827b88ff7'
d=json.loads(p.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['native_opens']==d['physical_opens']==11 and d['source_groups']==199 and d['source_attached_copper']==19845 and d['source_exact_parts']==483
assert d['source_unchanged'] is True and d['manufacturer_thermistor_review_pending'] is True
r={e['name']:e['result'] for e in d['evidence']};assert len(r)==15
for name in ['charger-ts','esp-en','display-clear','esp-front','esp-in3']:
 a=r[name];assert a['source_sha256']==source.BOARD_SHA and a['open_edges']==a['physical_opens']==11 and a['added_copper']==[]
 assert a['selected'] is a['pcb_written'] is a['complete_restoration'] is False
 assert a['split_source_groups']==a['unattached_source_copper']==a['orphan_copper']==[]
 assert all(not row['routed'] for row in a['routes'])
assert [a['search_outcome'] for a in r['charger-ts']['routes']]==['exhausted_grid','node_bound']
assert r['charger-ts']['routes'][0]['expanded_nodes']==3047
p=source.ROOT/'mechanical/review/esp-en-discovery-plan.json';assert source.sha(p)=='4db3dacd68cb8b0a42d83851dd729278b2df0125488a3806b0577236eb140b9f'
plan=json.loads(p.read_text());assert plan['source_sha256']==source.BOARD_SHA and plan['selected'] is plan['pcb_written'] is plan['complete_restoration'] is False
assert plan['poses']=={} and plan['retired_copper']==[] and len(plan['added_copper'])==193
assert Counter(a['via_type'] for a in plan['added_copper'])=={None:174,1:17,3:2}
assert {a['signature'][1] for a in plan['added_copper']}=={'ESP_EN'}
assert abs(sum(math.dist(a['signature'][2:4],a['signature'][4:6])/1e6 for a in plan['added_copper'] if a['via_type'] is None)-79.53166662895195)<1e-9
assert [(a['net'],len(a['lost'])) for a in plan['split_source_groups']]==[('GND',1),('+3V3_APP',26)]
a=r['esp-app-direct'];assert a['native_opens']==16 and a['physical_opens']==14 and len(a['orphan_copper'])==33 and a['complete_restoration'] is False
assert len(a['added_copper'])==196 and sum(v['found'] for v in a['repairs'])==1
assert len(r['esp-c70-lift']['variants'])==5 and r['esp-c70-lift']['best']['c70_group_pads']==22 and r['esp-c70-lift']['best']['native_opens']==16
for name,expanded in [('esp-ground',8089),('esp-ground-supported',15735),('esp-ground-wide',58261)]:
 a=r[name];assert a['routes'][0]['expanded_nodes']==expanded and a['routes'][0]['search_outcome']=='exhausted_grid'
 assert a['open_edges']==17 and a['physical_opens']==15 and a['selected'] is a['pcb_written'] is a['complete_restoration'] is False
assert r['esp-ground-front-lift']['routes'][0]['search_outcome']=='node_bound'
a=r['charger-ts-fine-access'];assert a['expanded_or_queued']==82637 and a['frontier']==0 and a['clear_capture_iu'] is None and a['path_iu']==[]
for name in ['thermistor-pose-screen','thermistor-offset-screen']:
 a=r[name];assert a['statistics']['poses']==1418 and a['geometry_clear_poses']==[] and a['selected'] is a['pcb_written'] is False and a['manufacturer_review_pending'] is True
controls=r['source-refill-control']['controls'];assert len(controls)==6
for a in controls:
 assert a['native_opens']==a['physical_opens']==11 and a['split_source_groups']==a['lost_source_copper']==a['orphan_copper']==[]
 assert len(a['zone_xor'])==9 and all(z['outlines']==0 and z['area']==0 for z in a['zone_xor'])
assert source.sha(source.OUTPUT)==source.BOARD_SHA
print('Eleven-open source preserved; bounded paths, partial supply repairs and thermistor screens remain unselected. Six unchanged-source refills/all54 zone XOR controls pass. No partial count is progress.')
