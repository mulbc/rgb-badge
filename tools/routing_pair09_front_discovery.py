# SPDX-License-Identifier: Apache-2.0
"""Unselected PAIR09 front-cell RAM study; never saves a PCB."""
import json,uuid,runpy
from pathlib import Path
import routing_r12_gate as r
from routing_pair01_supply import contact_catalog
ROOT=r.ROOT
PLAN=ROOT/'mechanical/review/pair09-front-ground-preserved-discovery-plan.json'
PLAN_SHA='1f09aa17b1975f9803d4ce51aeb51ba44c51698a40919dd1001869fb0155998c'
BUILD=ROOT/'hardware/coupon/rev-a/build/pair09-cell-discovery'

def load_plan():
 assert r.sha(PLAN)==PLAN_SHA and r.sha(r.OUTPUT)==r.BOARD_SHA
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==r.BOARD_SHA
 assert plan['selected'] is plan['pcb_written'] is plan['fabrication_release_allowed'] is False
 rows=plan['retired_copper'];assert len(rows)==len({row['uuid'] for row in rows})==271 and plan['retained_source_copper_items']==19205
 assert not any(row['signature'][1]=='GND' for row in rows) and len(plan['retained_shared_ground_uuids'])==6
 assert len(plan['private_selector_branch_uids'])==142 and set(plan['private_selector_branch_uids'])<={row['uuid'] for row in rows}
 assert plan['remaining_historical_centre_microvias']==546 and len(plan['front_fixed_template'])==10
 for ext,digest in r.PROFILES.items():assert r.sha(r.OUTPUT.with_suffix(ext))==digest
 return plan

def build_fixed():
 import pcbnew as p
 plan=load_plan()
 planpath=PLAN;assert r.sha(planpath)==PLAN_SHA;assert r.sha(r.OUTPUT)==plan['source_sha256']==r.BOARD_SHA
 b=p.LoadBoard(str(r.OUTPUT));old=p.LoadBoard(str(r.OUTPUT));h=r.helper();drop={row['uuid'] for row in plan['retired_copper']};assert len(drop)==271 and contact_catalog(old,drop)==plan['original_contacts'];held=[]
 for t in list(b.GetTracks()):
  if t.m_Uuid.AsString() in drop:b.Remove(t);held.append(t)
 assert len(held)==271
 for ref,pose in plan['poses'].items():
  fp=b.FindFootprintByReference(ref);fp.Flip(fp.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);fp.SetOrientationDegrees(pose['orientation_degrees']);fp.SetPosition(p.VECTOR2I(*pose['position_iu']))
 for ref,rows in plan['new_pad_positions'].items():
  assert [dict(uuid=q.m_Uuid.AsString(),pin=q.GetNumber(),position=list(q.GetPosition()),size=list(q.GetSize()),net=q.GetNetname()) for q in b.FindFootprintByReference(ref).Pads()]==rows
 add=runpy.run_path(str(ROOT/'tools/generate-gauge-supply-routing.py'))['add'];newrows=[]
 for row in plan['front_fixed_template']:
  row=dict(row,uuid=str(uuid.uuid5(uuid.NAMESPACE_URL,'rgb-badge-pair09-front-fixed:'+str(row['signature']))));add(b,row);newrows.append(row)
 working=dict(plan,added_copper=newrows)
 clearance=r.previous.previous.new_copper_clearance(b,working);holes=r.hole_audit(b,{row['uuid'] for row in newrows});print('FRONT_FIXED_CLEAR',clearance,holes,flush=True)
 p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();aa,original,oa=r.components(old);pp,current,attached=r.components(b);table={u:(g,cu) for g,(_,cu) in current.items() for u in g};splits=[]
 for g,(uid,cu) in original.items():
  if not g<=table[uid][0]:splits.append(dict(net=aa[uid].GetNetname(),original_group_pads=len(g),current_parts=sorted({len(table[u][0]) for u in g})))
 orphans={t.m_Uuid.AsString() for t in b.GetTracks()}-attached
 assert len(original)==206 and len(oa)==19476 and len(drop)==271
 assert len(current)==207 and len(attached)==len(list(b.GetTracks()))==19215
 assert not orphans and not ((oa-drop)-attached) and len(oa-drop)==19205
 assert b.GetConnectivity().GetUnconnectedCount(False)==len(current)-188==19
 assert {v['net'] for v in splits}=={'ROW_08_A','ROW_SEL_08'}
 for ref,pin,n in [('C71','2',197),('R18','1',42),('U31','12',32),('PAIR09','5',4)]:
  q=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);assert len(table[q.m_Uuid.AsString()][0])==n
 assert r.sha(r.OUTPUT)==r.BOARD_SHA
 result=dict(source_sha256=r.BOARD_SHA,native_opens=19,physical_opens=19,current_groups=207,original_groups=206,split_source_groups=splits,retained_attached_source_copper=19205,orphan_copper=0,main_ground_pads=197,main_vled_pads=42,main_usb_pads=32,gate_pads=4,clearance=clearance,hole_audit=holes,complete_restoration=False,selected=False,pcb_written=False,fabrication_release_allowed=False)
 return dict(b=b,old=old,plan=plan,drop=drop,newrows=newrows,result=result,held=held)
