#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Freeze bounded negative studies without claiming selected routing progress."""
import json
from collections import Counter
import routing_heartbeat as s
p=s.ROOT/'mechanical/review/fixed-routing-continuation-9-geometry.json';assert s.sha(p)=='f3a50fefabe634cecefbb568f65001d02dd8c2470097300d42c4fcd3fca3f8c6';d=json.loads(p.read_text())
assert d['source_sha256']==s.BOARD_SHA==s.sha(s.OUTPUT)
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['selected_native_opens']==d['selected_physical_opens']==9
assert len(d['studies'])==len({r['name'] for r in d['studies']})==26
rows={r['name']:r for r in d['studies']}
for r in rows.values():
 assert r['source_sha256']==s.BOARD_SHA and r['native_opens']==r['physical_opens']==9
 assert r['complete_source_restored'] is r['selected'] is r['pcb_written'] is r['fabrication_release_allowed'] is False
 assert r['orphan_copper']==[] and len(r['raw_report_sha256'])==len(r['search_tool_sha256'])==64
 assert r['raw_report'].startswith('hardware/coupon/rev-a/build/fixed-routing-9-discovery/')
 assert r['routes'] and all(v['routed'] is False for v in r['routes'])
for name,count in [('clear-window-upper',1498894),('clear-window-upper-reverse',959920),('clear-window-upper-fine',46508),('clear-window-upper-fine-reverse',57233),('clear-window-lower',1741787),('clear-window-lower-reverse',850203),('gclk-in2',81),('lat-in2',69),('sclk-in2',79),('clear-battery-inner-final',472315)]:
 r=rows[name]['routes'][0];assert r['search_outcome']=='exhausted_grid' and r['expanded_nodes']==count
for name in ['gclk-bottom-reverse','seen-surface-forward','seen-surface-length-forward']:
 r=rows[name]['routes'][0];assert r['search_outcome']=='node_bound' and r['expanded_nodes']==2000001
assert len(d['clear_window_input_control'])==3
for r in d['clear_window_input_control']:
 assert r['native_opens']==r['physical_opens']==9 and r['old_source_splits']==r['orphan_copper']==[] and r['original_faces_pass'] is True
assert d['clear_window_input_plan_sha256']=='074282b8efde74bac1eabf17dbafe486497ef24a8545ddea1c060203996df167'
assert set(d['clock_direct_access'])=={'27','28','29'}
for r in d['clock_direct_access'].values():assert r['geometry_clear']==r['hole_clear']==[] and r['sample_iu']==10000
poses=d['clock_driver_pose_screen'];assert len(poses)==49 and {tuple(r['offset']) for r in poses}=={(x,y) for x in range(-75000,75001,25000) for y in range(-75000,75001,25000)}
for r in poses:
 if r['offset']==[0,0]:assert r['geometry_clear_access']=={}
 else:assert r['external_pad_conflict']
p=s.ROOT/'mechanical/review/seen-front-access-plan.json';assert s.sha(p)==d['seen_front_access_plan_sha256']=='1eabe1c427263623f1919e8f9b93de4c237a3bb3c97f59d827cdfca95e29c1c2'
print('Nine-open continuation:26 bounded/rejected studies,49 negative driver poses and fine clock screens;source-preserving seen endpoints remain partial;selected board unchanged')
