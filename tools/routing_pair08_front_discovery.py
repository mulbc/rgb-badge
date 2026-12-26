# SPDX-License-Identifier: Apache-2.0
"""Frozen PAIR08 front-cell RAM discovery; never saves a PCB."""
import json,uuid,runpy
from pathlib import Path
import routing_pair09_front_cell as r
from routing_pair01_supply import contact_catalog
ROOT=r.ROOT
PLAN=ROOT/'mechanical/review/pair08-front-cell-discovery-plan.json'
PLAN_SHA='4ec85b29fa577993911a3d31ff7dad6d46f4d4c015abc9c23c38e09b9ec52238'
BUILD=ROOT/'hardware/coupon/rev-a/build/row-gate-followup'

def load_plan():
 assert r.sha(PLAN)==PLAN_SHA and r.sha(r.OUTPUT)==r.BOARD_SHA
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==r.BOARD_SHA
 assert plan['selected'] is plan['pcb_written'] is plan['fabrication_release_allowed'] is False
 assert len(plan['retired_copper'])==9 and plan['retained_source_copper_items']==19221
 assert not any(v['signature'][1] in ['GND','VLED'] for v in plan['retired_copper'])
 assert plan['expected_native_opens']==plan['expected_physical_opens']==16
 for ext,digest in r.PROFILES.items():assert r.sha(r.OUTPUT.with_suffix(ext))==digest
 return plan

def build_fixed():
 import pcbnew as p
 plan=load_plan()
 b=p.LoadBoard(str(r.OUTPUT));old=p.LoadBoard(str(r.OUTPUT));h=r.helper();drop={row['uuid'] for row in plan['retired_copper']};assert len(drop)==9 and contact_catalog(old,drop)==plan['original_contacts'];held=[]
 for t in list(b.GetTracks()):
  if t.m_Uuid.AsString() in drop:b.Remove(t);held.append(t)
 assert len(held)==9
 for ref,pose in plan['poses'].items():
  fp=b.FindFootprintByReference(ref);fp.Flip(fp.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);fp.SetOrientationDegrees(pose['orientation_degrees']);fp.SetPosition(p.VECTOR2I(*pose['position_iu']))
 for ref,rows in plan['new_pad_positions'].items():
  assert [dict(pin=q.GetNumber(),position=list(q.GetPosition()),net=q.GetNetname()) for q in b.FindFootprintByReference(ref).Pads()]==rows
 add=runpy.run_path(str(ROOT/'tools/generate-gauge-supply-routing.py'))['add'];newrows=[]
 for row in plan['front_fixed_template']:
  row=dict(row,uuid=str(uuid.uuid5(uuid.NAMESPACE_URL,'rgb-badge-pair08-front-fixed:'+str(row['signature']))));add(b,row);newrows.append(row)
 working=dict(plan,added_copper=newrows)
 clearance=r.new_copper_clearance(b,working);holes=r.hole_audit(b,{row['uuid'] for row in newrows});print('FRONT_FIXED_CLEAR',clearance,holes,flush=True)
 p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();aa,original,oa=r.components(old);pp,current,attached=r.components(b);table={u:(g,cu) for g,(_,cu) in current.items() for u in g};splits=[]
 for g,(uid,cu) in original.items():
  if not g<=table[uid][0]:splits.append(dict(net=aa[uid].GetNetname(),original_group_pads=len(g),current_parts=sorted({len(table[u][0]) for u in g})))
 orphans={t.m_Uuid.AsString() for t in b.GetTracks()}-attached
 result=dict(source_sha256=r.BOARD_SHA,fixed_added_copper=newrows,clearance=clearance,hole_audit=holes,native_opens=b.GetConnectivity().GetUnconnectedCount(False),physical_opens=len(current)-188,split_source_groups=splits,retained_source_cu_unattached=sorted((oa-drop)-attached),orphan_copper=sorted(orphans),groups={net:sorted(len(g) for g in current if pp[next(iter(g))].GetNetname()==net) for net in ['GND','VLED','ROW_07_A','ROW_SEL_07','ROW_GATE_07']},selected=False,pcb_written=False,complete_restoration=False,fabrication_release_allowed=False);
 assert len(original)==205 and len(oa)==19230 and len(current)==206
 assert len(attached)==len(list(b.GetTracks()))==19231 and not orphans
 assert not ((oa-drop)-attached) and b.GetConnectivity().GetUnconnectedCount(False)==18
 assert sorted(splits,key=lambda v:v['net'])==[dict(net='ROW_07_A',original_group_pads=18,current_parts=[2,16]),dict(net='ROW_SEL_07',original_group_pads=3,current_parts=[1,2])]
 assert result['groups']=={'GND':[197],'VLED':[42],'ROW_07_A':[2,16],'ROW_SEL_07':[1,2],'ROW_GATE_07':[4]}
 assert r.sha(r.OUTPUT)==r.BOARD_SHA
 return dict(b=b,old=old,plan=plan,drop=drop,newrows=newrows,result=result,held=held)
