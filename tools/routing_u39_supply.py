# SPDX-License-Identifier: Apache-2.0
"""Frozen additive U39 supply join; CAD continuity only."""
import json,math
from pathlib import Path
from collections import Counter
from decimal import Decimal
import routing_pair04_front_cell as previous
from routing_pair03_supply import fixed_structure
ROOT=previous.ROOT
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-u39-supply-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/u39-supply-routing-plan.json'
PLAN_SHA='fae013bec4254b286881426ff19937ee178baf419d6e1eb8ff9967a88239c2d2'
BOARD_SHA='d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709'
BUILD=ROOT/'hardware/coupon/rev-a/build/u39-supply-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper
check_drc=previous.check_drc

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen source/plan changed'
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['poses']=={} and plan['retired_copper']==[] and plan['selected'] is plan['fabrication_release_allowed'] is False
 assert len(plan['added_copper'])==37 and Counter(r['via_type'] for r in plan['added_copper'])=={None:34,1:2,3:1}
 return plan

def serialized_ledger(path,plan):
 old,new=serialized_copper(PARENT),serialized_copper(path);added={r['uuid']:r for r in plan['added_copper']}
 assert len(old)==19124 and old.keys()<=new.keys() and new.keys()-old.keys()==added.keys(),'Raw copper inventory changed'
 for uid in old:assert old[uid]==new[uid],'Original raw conductor changed: '+uid
 def iu(v):
  n=Decimal(v)*1000000;assert n==n.to_integral_value();return int(n)
 for uid,row in added.items():
  node=new[uid];a={v[0]:v[1:] for v in node if isinstance(v,list)};s=row['signature']
  if row['via_type'] is None:
   assert node[0]=='segment' and len(node)==7 and set(a)=={'start','end','width','layer','net','uuid'}
   actual=['track',a['net'][0],*map(iu,a['start']),*map(iu,a['end']),a['layer'][0],iu(a['width'][0])]
  else:
   assert node[:2]==['via','micro' if row['via_type']==1 else 'buried'] and len(node)==8 and set(a)=={'at','size','drill','layers','net','uuid'}
   actual=['via',a['net'][0],*map(iu,a['at']),*a['layers'],iu(a['size'][0]),iu(a['drill'][0])]
  assert actual==s,'Raw added conductor differs: '+uid

def connectivity(old,new,plan=None):
 plan=load_plan() if plan is None else plan;aa,original,oa=components(old);bb,current,attached=components(new)
 assert aa.keys()==bb.keys() and len(original)==203 and len(oa)==19124
 lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  assert g<=lookup[uid][0],'Original pad group split: '+aa[uid].GetNetname()
  assert cu<=lookup[uid][1],'Original attached conductor lost: '+aa[uid].GetNetname()
 assert len(attached)==len(list(new.GetTracks()))==19161,'Orphan/unexpected copper'
 def size(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return len(lookup[q.m_Uuid.AsString()][0])
 assert size('C71','2')==197 and size('R18','1')==42 and size('U31','12')==size('U39','5')==33
 assert size('U39','1')==size('U39','2')==2 and size('U39','6')==4
 assert plan['goal_source_copper_uuid'] in lookup[plan['source_pad_uuid']][1]
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False)
 assert native==len(current)-nets==14 and len(current)==202 and nets==188
 return dict(native_opens=14,physical_opens=14,prior_groups_preserved=203,current_groups=202,nets=188,retained_attached_source_copper=19124,copper_items=19161,main_ground_pads=197,main_vled_pads=42,main_usb_pads=33,orphan_copper=0)

def audit(path,plan=None):
 import pcbnew as p
 path=Path(path);plan=load_plan() if plan is None else plan;assert plan==load_plan();serialized_ledger(path,plan)
 assert fixed_structure(PARENT)==fixed_structure(path),'Original nonconductor declarations changed'
 for ext,digest in PROFILES.items():assert sha(path.with_suffix(ext))==digest and PARENT.with_suffix(ext).read_bytes()==path.with_suffix(ext).read_bytes(),'Profile changed'
 old,new=(p.LoadBoard(str(v)) for v in [PARENT,path]);h=helper();ot={t.m_Uuid.AsString():t for t in old.GetTracks()};nt={t.m_Uuid.AsString():t for t in new.GetTracks()};added={r['uuid'] for r in plan['added_copper']}
 assert nt.keys()-ot.keys()==added and ot.keys()<=nt.keys()
 assert len(list(new.GetFootprints()))==len(list(old.GetFootprints()))==483
 for uid,t in ot.items():
  assert h['signature'](old,t)==h['signature'](new,nt[uid])
  if isinstance(t,p.PCB_VIA):assert t.GetViaType()==nt[uid].GetViaType()
 length=0
 for row in plan['added_copper']:
  t=nt[row['uuid']];assert list(h['signature'](new,t))==row['signature'] and t.GetNetname()=='+3V3_USB'
  if isinstance(t,p.PCB_VIA):
   assert int(t.GetViaType())==row['via_type'];span=(t.TopLayer(),t.BottomLayer())
   assert (row['via_type']==1 and span in [(p.In3_Cu,p.In4_Cu),(p.In4_Cu,p.B_Cu)] and t.GetWidth(t.TopLayer())==300000 and t.GetDrillValue()==100000) or (row['via_type']==3 and span==(p.In2_Cu,p.In3_Cu) and t.GetWidth(t.TopLayer())==500000 and t.GetDrillValue()==300000),'Unsupported new via'
  else:assert t.GetLayer() in [p.B_Cu,p.In3_Cu,p.In2_Cu] and t.GetWidth()==200000 and t.GetStart()!=t.GetEnd();length+=t.GetLength()/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<12
 # Require direct actual new contact to each frozen original terminal.
 goal=ot[plan['goal_source_copper_uuid']];source=next(q for fp in old.GetFootprints() for q in fp.Pads() if q.m_Uuid.AsString()==plan['source_pad_uuid'])
 for port in [source,goal]:
  assert any(port.IsOnLayer(l) and nt[u].IsOnLayer(l) and port.GetEffectiveShape(l).Collide(nt[u].GetEffectiveShape(l),0) for u in added for l in [p.B_Cu,p.In2_Cu]),'Frozen original terminal contact lost'
 result=connectivity(old,new,plan);result.update(exact_part_inventory=483,retired_copper=0,added_copper=37,added_track_length_mm=length,historical_unsupported_centre_microvias=541,hole_audit=hole_audit(new,added),new_copper_clearance=previous.new_copper_clearance(new,plan),unchanged_source_profiles=True,exact_nonconductor_declarations=True,fabrication_release_allowed=False)
 return result
