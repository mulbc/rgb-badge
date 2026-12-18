#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the explicit partial two-signal replacement; no completed join."""
import json
from collections import Counter
import routing_heartbeat as source
plan=source.ROOT/'mechanical/review/boot-column-access-plan.json'
assert source.sha(plan)=='12c112c90c1e9a3d91b7c16bafd6b18ec353e849563a1231443834e6a7d1bb1f'
d=json.loads(plan.read_text());assert d['source_sha256']==source.BOARD_SHA==source.sha(source.OUTPUT)
assert d['selected'] is d['fabrication_release_allowed'] is d['complete_signal_join'] is d['complete_restoration'] is d['pcb_written'] is False
assert d['poses']=={} and d['profiles']==source.PROFILES
assert d['native_opens']==d['physical_opens']==10 and d['original_groups']==197 and d['source_attached_copper_retained_as_items']==20243
rows=d['added_copper'];ids={r['uuid'] for r in rows};retired={r['uuid']:r for r in d['retired_copper']}
assert len(rows)==len(ids)==19 and Counter(r['via_type'] for r in rows)=={None:12,1:6,3:1}
assert set(retired)=={'b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee','c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad'}
assert retired['b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee']['signature']==['track','COL_05_B',84750000,8900000,77950000,8900000,'In4.Cu',200000]
assert retired['c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad']['signature']==['track','MODE_BOOT_N',84950000,4100000,84950000,8450000,'In3.Cu',200000]
assert not ids & source.serialized_copper(source.OUTPUT).keys()
boot=json.loads((source.ROOT/'mechanical/review/boot-bypass-access-plan.json').read_text())
assert {r['uuid']:r for r in rows if r['signature'][1]=='MODE_BOOT_N'}=={r['uuid']:r for r in boot['added_copper']}
for row in rows:
 s=row['signature'];assert s[1] in ('MODE_BOOT_N','COL_05_B','LED_LAT','GND')
 if row['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[2:4]!=s[4:6]
 elif row['via_type']==1:assert s[0]=='via' and s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
 else:assert row['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]
checkpoint=source.ROOT/'mechanical/review/boot-column-access-checkpoint.json'
assert source.sha(checkpoint)=='6940ef05f52db980c4fdeaacbe1f4087dbba7ba406af651da2f200fe13511e78'
a=json.loads(checkpoint.read_text())
assert a['input_plan_sha256']==source.sha(plan) and a['source_sha256']==source.BOARD_SHA
assert a['status']=='PASS_PARTIAL_TWO_SIGNAL_ACCESS_ONLY' and a['selected'] is a['pcb_written'] is a['complete_restoration'] is a['fabrication_release_allowed'] is False
assert a['full_captures']==7 and a['geometry_pass'] is True and a['fixed_parts']==483 and a['current_copper_items']==20262
assert a['retained_original_copper']==20243 and a['original_groups']==197 and a['boot_physical_pads']==6
assert a['retired_copper']==d['retired_copper'] and a['added_copper']==rows
assert len(a['refills'])==3 and all(r=={'native':10,'physical':10,'source_splits':[{'net':'COL_05_B','lost_pads':1,'lost_retained_cu':1}],'orphan_copper':[],'original_faces':True} for r in a['refills'])
print('Coupled boot/column access: exact19 additions/two named replacements,three10-open refills with expected column split only; incomplete/unselected')
