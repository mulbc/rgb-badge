# SPDX-License-Identifier: Apache-2.0
"""Frozen complete heartbeat restoration; CAD continuity only."""
import json,math
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal
import routing_esp_reset as previous
from routing_pair03_supply import fixed_structure
from routing_gauge_supply import contacts
ROOT=previous.ROOT
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-heartbeat-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/heartbeat-routing-plan.json'
PLAN_SHA='5d7d57d59f6ed4d3723fd6256a8bcccaa25327562341e56950d588609b3e54ee'
BOARD_SHA='6b4f116f7d78d1094c59dc79399172c7375d1b3a47f1cd3812dc8d48c1e97838'
BUILD=ROOT/'hardware/coupon/rev-a/build/heartbeat-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper
check_drc=previous.check_drc
new_copper_clearance=previous.new_copper_clearance

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen source/plan changed'
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['poses']=={} and plan['retired_copper']==[] and plan['selected'] is plan['fabrication_release_allowed'] is False
 assert len(plan['added_copper'])==173 and Counter(r['via_type'] for r in plan['added_copper'])=={None:145,1:22,3:6}
 assert Counter(r['signature'][1] for r in plan['added_copper'])=={'DISPLAY_HEARTBEAT':173}
 assert len(plan['original_contacts'])==2 and len(plan['original_current_plane_contacts'])==0
 return plan

def serialized_ledger(path,plan):
 old,new=serialized_copper(PARENT),serialized_copper(path);added={r['uuid']:r for r in plan['added_copper']}
 assert len(old)==20072 and old.keys()<=new.keys() and new.keys()-old.keys()==added.keys(),'Raw Cu inventory changed'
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
 assert aa.keys()==bb.keys() and len(original)==198 and len(oa)==20072
 lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  assert g<=lookup[uid][0],'Original pad group split: '+aa[uid].GetNetname()
  assert cu<=lookup[uid][1],'Original attached Cu lost: '+aa[uid].GetNetname()
 assert len(attached)==len(list(new.GetTracks()))==20245,'Orphan/unexpected Cu'
 def group(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return lookup[q.m_Uuid.AsString()]
 for ref,pin,count in [('C71','2',197),('R18','1',42),('R9','1',42),('R10','1',42),('U31','12',33),('U39','5',33),('R61','2',33),('U48','6',47),('U38','1',3),('U35','2',2),('U31','1',3),('U31','2',3),('R106','1',47),('R71','1',8),('TP32','1',8)]:assert len(group(ref,pin)[0])==count,(ref,pin,count)
 assert group('U31','1')[0]==group('U33','4')[0]==group('J1','A5')[0]
 assert group('U31','1')[0].isdisjoint(group('U31','2')[0]),'CC1/CC2 merged'
 assert group('R71','1')[0]==group('TP32','1')[0],'Actual input sense group not joined'
 reset={next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin).m_Uuid.AsString() for ref,pin in [('C5','1'),('R43','2'),('TP2','1'),('U3','3'),('U51','3')]}
 assert group('U51','3')[0]==frozenset(reset),'Complete five-pad reset group not joined'
 heartbeat={next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin).m_Uuid.AsString() for ref,pin in [('U48','2'),('R103','1'),('U3','8'),('U47','4')]}
 assert group('U48','2')[0]==frozenset(heartbeat),'Complete four-pad heartbeat group not joined' 
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False)
 assert native==len(current)-nets==9 and len(current)==197 and nets==188
 return dict(native_opens=9,physical_opens=9,prior_groups_preserved=198,current_groups=197,nets=188,retained_attached_source_copper=20072,copper_items=20245,main_ground_pads=197,main_vled_pads=42,main_usb_pads=33,application_pads=47,charger_reference_pads=3,gauge_pads=2,cc1_pads=3,cc2_pads=3,vbus_pads=8,reset_pads=5,heartbeat_pads=4,orphan_copper=0)

def plane_contacts(old,new,plan):
 import pcbnew as p
 oldzones={z.m_Uuid.AsString():z for z in old.Zones()};newzones={z.m_Uuid.AsString():z for z in new.Zones()};original={o.m_Uuid.AsString():o for o in list(old.GetTracks())+[q for fp in old.GetFootprints() for q in fp.Pads()]};added={t.m_Uuid.AsString():t for t in new.GetTracks()};result=[]
 for row in plan['original_current_plane_contacts']:
  l=old.GetLayerID(row['layer']);zid=row['zone_uuid'];w=original[row['source_witness_uuid']];o=added[row['added_uuid']];unit=oldzones[zid].GetFilledPolysList(l).UnitSet(row['source_polygon'])
  assert w.GetNetname()==o.GetNetname()==row['net'] and w.IsOnLayer(l) and o.IsOnLayer(l)
  assert unit.Collide(w.GetEffectiveShape(l),0) and unit.Collide(o.GetEffectiveShape(l),0),'Actual original polygon contact lost'
  filled=newzones[zid].GetFilledPolysList(l);matches=[i for i in range(filled.OutlineCount()) if filled.UnitSet(i).Collide(w.GetEffectiveShape(l),0) and filled.UnitSet(i).Collide(o.GetEffectiveShape(l),0)]
  assert matches,'Actual current polygon/witness contact lost'
  result.append(dict(row,actual_current_polygons=matches))
 return result

def full_capture_clearance(board,added):
 """Screen full designed annuli independently of unused-pad flashing."""
 import pcbnew as p
 objects=list(board.GetTracks())+[q for fp in board.GetFootprints() for q in fp.Pads()];layers=list(board.GetEnabledLayers().CuStack());bins=defaultdict(dict)
 def cells(box):return [(x,y) for x in range(box.GetX()//1000000,box.GetRight()//1000000+1) for y in range(box.GetY()//1000000,box.GetBottom()//1000000+1)]
 for o in objects:
  box=o.GetBoundingBox();box.Inflate(200000)
  for layer in layers:
   if o.IsOnLayer(layer):
    for c in cells(box):bins[(layer,*c)][o.m_Uuid.AsString()]=o
 checked=0
 for v in objects:
  if not isinstance(v,p.PCB_VIA) or v.m_Uuid.AsString() not in added:continue
  checked+=1
  for layer in layers:
   if not v.IsOnLayer(layer):continue
   circle=p.SHAPE_CIRCLE(v.GetPosition(),v.GetWidth(layer)//2)
   for o in {u:o for c in cells(v.GetBoundingBox()) for u,o in bins[(layer,*c)].items()}.values():
    if o.GetNetCode()==v.GetNetCode():continue
    shape=p.SHAPE_CIRCLE(o.GetPosition(),o.GetWidth(layer)//2) if isinstance(o,p.PCB_VIA) else o.GetEffectiveShape(layer)
    assert not p.SHAPE.Collide(circle,shape,199990),'Full designed capture clearance: '+v.m_Uuid.AsString()+'/'+o.m_Uuid.AsString()
 assert checked==28
 return dict(full_designed_vias=checked,clearance_mm=.2,unused_pad_flashing_not_a_clearance_exception=True)

def original_via_faces(board):
 import pcbnew as p
 tracks={t.m_Uuid.AsString():t for t in board.GetTracks()};zone=next(z for z in board.Zones() if z.GetNetname()=='+3V3_APP' and z.GetLayer()==p.In4_Cu);filled=zone.GetFilledPolysList(p.In4_Cu);result={}
 for uid in ['ebc4a888-5a2a-58ba-9ea3-27b260391db6','b3b043f6-9058-538a-accf-e591e642c034']:
  v=tracks[uid];matches=[i for i in range(filled.OutlineCount()) if filled.UnitSet(i).Collide(v.GetEffectiveShape(p.In4_Cu),0)]
  assert matches,'Original APP In4 via face lost: '+uid
  result[uid]=matches
 return result

def ground_faces(board):
 import pcbnew as p
 tracks=list(board.GetTracks());zone=next(z for z in board.Zones() if z.GetNetname()=='GND' and z.GetLayer()==p.In2_Cu);fill=zone.GetFilledPolysList(p.In2_Cu);result={}
 for xy in [(51900000,10100000),(50575000,9600000)]:
  v=next(t for t in tracks if isinstance(t,p.PCB_VIA) and t.GetNetname()=='GND' and tuple(t.GetPosition())==xy and t.TopLayer()==p.In2_Cu and t.BottomLayer()==p.In3_Cu);matches=[i for i in range(fill.OutlineCount()) if fill.UnitSet(i).Collide(p.SHAPE_CIRCLE(v.GetPosition(),v.GetWidth(p.In2_Cu)//2),0)];assert matches,'Ground In2 face lost: '+str(xy);result[','.join(map(str,xy))]=matches
 return result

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
 stack=[p.F_Cu,p.In1_Cu,p.In2_Cu,p.In3_Cu,p.In4_Cu,p.B_Cu];outer={frozenset(z) for z in zip(stack,stack[1:]) if set(z)!={p.In2_Cu,p.In3_Cu}};length=0.;signal=0.
 for row in plan['added_copper']:
  t=nt[row['uuid']];assert list(h['signature'](new,t))==row['signature'] and t.GetNetname()=='DISPLAY_HEARTBEAT'
  if isinstance(t,p.PCB_VIA):
   assert int(t.GetViaType())==row['via_type'];span=frozenset([t.TopLayer(),t.BottomLayer()])
   assert (row['via_type']==1 and span in outer and t.GetWidth(t.TopLayer())==300000 and t.GetDrillValue()==100000) or (row['via_type']==3 and span==frozenset([p.In2_Cu,p.In3_Cu]) and t.GetWidth(t.TopLayer())==500000 and t.GetDrillValue()==300000),'Unsupported new via'
  else:
   assert t.GetLayer() in stack and (t.GetWidth()==200000 or row['signature']==plan['exact_neck_signature']) and t.GetStart()!=t.GetEnd();length+=t.GetLength()/1e6
   signal+=t.GetLength()/1e6
 assert abs(length-plan['conductor_mm'])<1e-8 and length<180 and abs(signal-length)<1e-8
 assert plan['exact_neck_signature']==['track','DISPLAY_HEARTBEAT',110000000,27750000,110000000,27250000,'B.Cu',120000]
 assert sum(row['signature']==plan['exact_neck_signature'] for row in plan['added_copper'])==1
 neck=next(nt[row['uuid']] for row in plan['added_copper'] if row['signature']==plan['exact_neck_signature']);fp=new.FindFootprintByReference('U48');fp.BuildCourtyardCaches();assert fp.GetCourtyard(p.B_CrtYd).Collide(neck.GetEffectiveShape(p.B_Cu),0) and neck.GetLength()==500000
 assert contacts(old,new,added)==plan['original_contacts'],'Original finite contacts differ'
 result=connectivity(old,new,plan);result.update(full_capture_clearance=full_capture_clearance(new,added),original_app_via_in4_faces=original_via_faces(new),ground_in2_faces=ground_faces(new),exact_part_inventory=483,retired_copper=0,added_copper=173,new_tracks=145,new_outer_microvias=22,new_mechanical_cores=6,added_track_length_mm=length,heartbeat_track_length_mm=signal,exact_local_neck_mm=.5,historical_unsupported_centre_microvias=541,hole_audit=hole_audit(new,added),new_copper_clearance=new_copper_clearance(new,plan),actual_original_contacts=len(plan['original_contacts']),actual_plane_contacts=plane_contacts(old,new,plan),unchanged_source_profiles=True,exact_nonconductor_declarations=True,fabrication_release_allowed=False)
 return result
