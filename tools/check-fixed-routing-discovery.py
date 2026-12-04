#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check frozen fixed-part studies without mistaking a stale counter for progress."""
import json
import routing_u39_supply as source
p=source.ROOT/'mechanical/review/fixed-gauge-outer-discovery-14.json'
assert source.sha(p)=='7c94752de87b2106afc81bd4a365bd21cbd84633615b435711517ce509640c91'
d=json.loads(p.read_text());assert source.sha(source.OUTPUT)==d['source_sha256']==source.BOARD_SHA
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['native_opens']==d['physical_opens']==14 and d['original_groups_preserved']==202 and d['retained_attached_source_copper']==19161 and d['new_copper']==0
assert (d['source_endpoints'],d['target_endpoints'])==(360,4359)
assert len(d['evidence'])==3 and d['manufacturer_pin_package_recheck_pending'] is True
forward,reverse,audit=[v['result'] for v in d['evidence']]
for r in [forward,reverse]:
 assert r['source_sha256']==source.BOARD_SHA and r['pcb_written'] is r['selected'] is False and r['complete_restoration'] is False
 assert r['physical_opens']==14 and r['added_tracks_and_vias']==0 and r['tracks_and_vias']==19161
 assert r['orphan_copper']==r['split_source_groups']==r['unattached_source_copper']==[]
 assert len(r['routes'])==1 and r['routes'][0]['routed'] is False and r['routes'][0]['search_outcome']=='node_bound' and r['routes'][0]['expanded_nodes']==400001
assert forward['open_edges']==0 and reverse['open_edges']==14
assert audit['raw_search_open_edges_was_stale'] is audit['raw_search_open_edges_is_not_progress'] is True
assert audit['raw_search_report_sha256']==d['evidence'][0]['sha256'] and audit['native_opens']==audit['physical_opens']==14
assert source.sha(source.OUTPUT)==source.BOARD_SHA
print('Two bounded gauge searches are unselected; independent source count is14, all202 groups/19161 Cu retained, no PCB or join. The stale raw zero is explicitly rejected as progress.')

p=source.ROOT/'mechanical/review/fixed-charger-reference-outer-discovery-14.json'
assert source.sha(p)=='e89fb48c88c0d7544e4fe2554549ddad6e49223e35c50fc887ca4cd4556066d8'
d=json.loads(p.read_text());assert d['source_sha256']==source.BOARD_SHA
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['native_opens']==d['physical_opens']==14 and d['original_groups_preserved']==202 and d['retained_attached_source_copper']==19161 and d['new_copper']==0
assert (d['source_endpoints'],d['target_endpoints'])==(895,1664) and d['manufacturer_pages_visually_rechecked']==[4,54]
for e in d['evidence']:
 r=e['result'];assert r['source_sha256']==source.BOARD_SHA and r['pcb_written'] is r['selected'] is False and r['complete_restoration'] is False
 assert r['open_edges']==r['physical_opens']==14 and r['added_tracks_and_vias']==0 and r['tracks_and_vias']==19161
 assert r['orphan_copper']==r['split_source_groups']==r['unattached_source_copper']==[]
 assert len(r['routes'])==1 and r['routes'][0]['routed'] is False and r['routes'][0]['expanded_nodes']==400001 and r['routes'][0]['search_outcome']=='node_bound'
print('Both charger-reference outer searches are unselected with14 matching opens and all original groups/Cu retained; no PCB or join.')

p=source.ROOT/'mechanical/review/charger-reference-inner-discovery-plan.json'
assert source.sha(p)=='fcb6018b2854549b46f07d010eaa8ae976d576cd30b3853f6c5a6be006190aa3'
rejected=json.loads(p.read_text());assert rejected['source_sha256']==source.BOARD_SHA and rejected['selected'] is rejected['pcb_written'] is False and rejected['retired_copper']==[] and rejected['poses']=={}
assert len(rejected['added_copper'])==112 and len(rejected['original_split_evidence'])==1 and rejected['original_split_evidence'][0]['net']=='+3V3_APP' and len(rejected['original_split_evidence'][0]['lost'])==6
p=source.ROOT/'mechanical/review/charger-reference-routing-plan.json'
assert source.sha(p)=='42ce57aea113ff962e5d2f426b574cc40a6f8ee7cb1ca199cb73046291202c3f'
complete=json.loads(p.read_text());assert complete['source_sha256']==source.BOARD_SHA and complete['selected'] is complete['fabrication_release_allowed'] is False
before={r['uuid']:r for r in rejected['added_copper']};after={r['uuid']:r for r in complete['added_copper']};retained=before.keys()&after.keys();removed=before.keys()-after.keys();added=after.keys()-before.keys()
assert len(retained)==97 and len(removed)==15 and len(added)==10
for uid in retained:assert before[uid]==after[uid]
assert sum(before[u]['via_type'] is None for u in removed)==13 and sum(before[u]['via_type']==1 for u in removed)==2
for uid in added:
 r=after[uid];sig=r['signature'];assert r['via_type'] is None and sig[0:2]==['track','CHARGER_EN2'] and sig[6:]==['In3.Cu',200000]
assert complete['ram_validation']['complete_restoration'] is True and complete['ram_validation']['application_pads']==47 and complete['ram_validation']['native_opens']==complete['ram_validation']['physical_opens']==13
print('Rejected112-item APP-splitting path stays unselected; exact97 retained proposed Cu/15 omissions/10 In3 replacements freeze the complete13-open RAM plan. PCB qualification remains separate.')

import routing_usb_cc1 as cc1
p=source.ROOT/'mechanical/review/usb-cc1-full-stack-discovery-plan.json'
assert source.sha(p)=='bde37b8171544aec2e6a512c97e7677f9396d123f5f07e83ed6d4d0488d438f2'
rejected=json.loads(p.read_text());assert rejected['source_sha256']==cc1.PARENT_SHA and rejected['selected'] is rejected['pcb_written'] is False
p=source.ROOT/'mechanical/review/usb-cc1-routing-first-plan.json'
assert source.sha(p)=='68448fef067a5679477f480f27faf042e4517c8a74724aa03ee4001067f3b780'
first=json.loads(p.read_text());assert first['selected'] is first['fabrication_release_allowed'] is False
signal={r['uuid']:r for r in rejected['added_copper']};before={r['uuid']:r for r in first['added_copper']};after={r['uuid']:r for r in cc1.load_plan()['added_copper']}
assert len(signal)==310 and len(before)==366 and len(after)==385 and signal.keys()<=before.keys()
for uid,row in signal.items():assert before[uid]==row
assert before.keys()-after.keys()=={'0919213e-b340-45f5-bcb9-d17619b46a7f','cd8f11c6-3f0c-4256-a3fd-7c90cc819c75'}
assert len(before.keys()&after.keys())==364 and len(after.keys()-before.keys())==21
for uid in before.keys()&after.keys():assert before[uid]==after[uid]
for uid in after.keys()-before.keys():
 row=after[uid];assert row['via_type'] is None and row['signature'][0:2]==['track','USB_CC1'] and row['signature'][6:]==['In1.Cu',200000]
plan=cc1.load_plan();assert plan['tail_correction']['original_endpoint_iu']==[106700000,17500000] and plan['ram_validation']['complete_restoration'] is True and plan['ram_validation']['native_opens']==plan['ram_validation']['physical_opens']==12
print('Rejected310-item supply-splitting path and366-item dangling prototype remain unselected; corrected385-item full plan retains364 proposed Cu and replaces only two failed leads with21 In1 tracks. Full source preservation and PCB qualification remain separate.')

# Frozen failures on the selected12-open source; computational bounds are not impossibility proofs.
p=source.ROOT/'mechanical/review/fixed-reset-latch-discovery-12.json'
assert source.sha(p)=='e5888df4810f8e21e8c7f538a2f6ef727dded5b47c8437297fe4b8a43cdc335a'
d=json.loads(p.read_text());assert d['source_sha256']==cc1.BOARD_SHA and source.sha(cc1.OUTPUT)==cc1.BOARD_SHA
assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is False
assert d['native_opens']==d['physical_opens']==12 and d['original_groups']==200 and d['retained_source_copper']==19653 and d['new_selected_copper']==0
assert len(d['searches'])==8 and len(d['local_screens'])==3
for e in d['searches']:
 r=e['result'];assert r['source_sha256']==cc1.BOARD_SHA and r['pcb_written'] is r['selected'] is False
 assert r['open_edges']==r['physical_opens']==12 and r['original_groups']==200 and r['tracks_and_vias']==19653 and r['added_copper']==[] and r['added_tracks_and_vias']==0
 assert r['orphan_copper']==r['split_source_groups']==r['unattached_source_copper']==[] and r['complete_restoration'] is False
 assert len(r['routes'])==1 and r['routes'][0]['routed'] is False
 q=r['routes'][0]
 if q['search_outcome']=='exhausted_grid':assert q['net']=='LED_LAT' and q['expanded_nodes']==299
 else:assert q['search_outcome']=='node_bound' and q['expanded_nodes']==r['max_nodes']+1 and r['max_nodes'] in [600000,2000000]
for e,count in zip(d['local_screens'],[7038,7038,12432]):
 r=e['result'];assert r['source_sha256']==cc1.BOARD_SHA and r['pcb_written'] is r['selected'] is False and r['native_opens']==12
 assert r['grid_iu']==5000 and r['expanded_or_queued']==count and r['frontier']==0 and r['clear_capture_iu'] is None and r['path_iu']==[]
print('Eight bounded reset/latch searches and three finer local access screens remain unselected at12 opens; no new selected Cu or narrow rule. Coupled replacement study remains separate.')
