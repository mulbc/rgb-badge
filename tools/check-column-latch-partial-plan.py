#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Pin the rejected intermediate whose unchanged open count hides a column split."""
import json
from collections import Counter
import routing_usb_cc1 as source
PLAN=source.ROOT/'mechanical/review/column-latch-partial-ground-plan.json'
SHA='fb79e63583ce1abda0679100dad4fa40c2bb29f9129f6194d74fb7a36d9293e3'
def load_plan():
 assert source.sha(source.OUTPUT)==source.BOARD_SHA and source.sha(PLAN)==SHA
 d=json.loads(PLAN.read_text());assert d['source_sha256']==source.BOARD_SHA and d['profiles']==source.PROFILES
 assert d['selected'] is d['pcb_written'] is d['fabrication_release_allowed'] is d['complete_restoration'] is d['all_original_groups_preserved'] is False
 assert d['native_opens']==d['physical_opens']==12 and d['original_groups']==200 and d['source_attached_copper_retained_as_items']==19652 and d['orphan_copper']==0 and d['ground_pad_count']==197 and d['poses']=={}
 assert d['original_split_evidence']==[dict(net='COL_05_B',source_pad_group_count=17,current_pad_group_counts=[1,16])]
 assert d['retired_copper']==[dict(uuid='b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee',signature=['track','COL_05_B',84750000,8900000,77950000,8900000,'In4.Cu',200000],via_type=None)]
 rows=d['added_copper'];assert len(rows)==len({r['uuid'] for r in rows})==142
 assert Counter((r['signature'][1],r['via_type']) for r in rows)=={('LED_LAT',None):128,('LED_LAT',1):8,('GND',None):3,('COL_05_B',None):2,('COL_05_B',1):1}
 for r in rows:
  s=r['signature']
  if r['via_type'] is None:assert s[0]=='track' and s[7]==200000
  else:assert r['via_type']==1 and s[0]=='via' and s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
 return d
if __name__=='__main__':
 load_plan();print('Rejected intermediate stays unselected:12 matching opens hides old COL_05_B17 split1+16 despite the LAT join and restored197-pad ground. No PCB or narrow rule is adopted.')
