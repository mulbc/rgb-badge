#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Keep ten-open diagnostic failures and the RAM-nine candidate distinct."""
import json
import routing_esp_reset as source
p=source.ROOT/'mechanical/review/fixed-routing-discovery-10.json'
assert source.sha(p)=='075029f132176b9d565fd990a6d218f411b4a5e08f9a2e5075e1a4ab23ccc0fb'
d=json.loads(p.read_text());assert d['selected_source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected_native_opens']==d['selected_physical_opens']==10 and d['selected'] is d['fabrication_release_allowed'] is False
rows={r['name']:r for r in d['studies']};assert len(rows)==10
for r in rows.values():
 assert r['source_sha256']==source.BOARD_SHA and r['selected'] is r['pcb_written'] is r['fabrication_release_allowed'] is False
 if 'unattached_source_copper_count' in r:assert r['unattached_source_copper_count']==r['orphan_copper_count']==0 and r['split_source_groups']==[]
for name in ['heartbeat','heartbeat-cap']:assert rows[name]['routes'][0]['search_outcome']=='no_usable_grid_endpoint'
for name in ['gclk','gclk-cap']:assert rows[name]['routes'][0]['search_outcome']=='exhausted_grid' and rows[name]['routes'][0]['expanded_nodes']==81
assert rows['heartbeat-seen']['routes'][0]['search_outcome']=='node_bound' and rows['heartbeat-seen']['routes'][0]['expanded_nodes']==2000001
for name,count,states in [('seen-reverse-cap',117,19386),('heartbeat-neck',134,212641),('heartbeat-neck-in3-reverse',112,38735)]:
 r=rows[name]['routes'][0];assert r['search_outcome']=='existing_pad_cluster_split_after_zone_refill' and r['rejected_added_copper_count']==count and r['expanded_nodes']==states and r['rejected_pad_splits']
 assert rows[name]['open_edges']==rows[name]['physical_opens']==10
r=rows['heartbeat-neck-front'];assert r['complete_restoration'] and r['open_edges']==r['physical_opens']==9 and r['added_copper_count']==173 and r['routes'][0]['expanded_nodes']==613866
assert rows['heartbeat-fine-access']['clear_capture_iu'] is None and rows['heartbeat-fine-access']['expanded_or_queued']==1
print('Ten-open continuation: nine bounded negative/partial controls and one unselected RAM-nine candidate remain distinct; no native selection waiver')
