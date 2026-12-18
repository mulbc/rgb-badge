# SPDX-License-Identifier: Apache-2.0
"""Frozen complete CC1/supply restoration; CAD continuity only."""
import json,math
from pathlib import Path
from collections import Counter
from decimal import Decimal
import routing_charger_reference as previous
from routing_pair03_supply import fixed_structure
from routing_gauge_supply import contacts
ROOT=previous.ROOT
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-usb-cc1-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/usb-cc1-routing-plan.json'
PLAN_SHA='b1a596994e86903cd83afb5ce3f900fe23e0afb4bd9b88df9c3b93aa0c89c5dc'
BOARD_SHA='6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77'
BUILD=ROOT/'hardware/coupon/rev-a/build/usb-cc1-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper
check_drc=previous.check_drc
new_copper_clearance=previous.previous.previous.new_copper_clearance

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen source/plan changed'
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['poses']=={} and plan['retired_copper']==[] and plan['selected'] is plan['fabrication_release_allowed'] is False
 assert len(plan['added_copper'])==385 and Counter(r['via_type'] for r in plan['added_copper'])=={None:367,1:11,3:7}
 assert Counter(r['signature'][1] for r in plan['added_copper'])=={'USB_CC1':329,'VLED':11,'+3V3_USB':45}
 assert len(plan['original_contacts'])==25 and len(plan['original_current_plane_contacts'])==4
 return plan

def serialized_ledger(path,plan):
 old,new=serialized_copper(PARENT),serialized_copper(path);added={r['uuid']:r for r in plan['added_copper']}
 assert len(old)==19268 and old.keys()<=new.keys() and new.keys()-old.keys()==added.keys(),'Raw Cu inventory changed'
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
 assert aa.keys()==bb.keys() and len(original)==201 and len(oa)==19268
 lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  assert g<=lookup[uid][0],'Original pad group split: '+aa[uid].GetNetname()
  assert cu<=lookup[uid][1],'Original attached Cu lost: '+aa[uid].GetNetname()
 assert len(attached)==len(list(new.GetTracks()))==19653,'Orphan/unexpected Cu'
 def group(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return lookup[q.m_Uuid.AsString()]
 for ref,pin,count in [('C71','2',197),('R18','1',42),('R9','1',42),('R10','1',42),('U31','12',33),('U39','5',33),('R61','2',33),('U48','6',47),('U38','1',3),('U35','2',2),('U31','1',3),('U31','2',3)]:assert len(group(ref,pin)[0])==count,(ref,pin,count)
 assert group('U31','1')[0]==group('U33','4')[0]==group('J1','A5')[0]
 assert group('U31','1')[0].isdisjoint(group('U31','2')[0]),'CC1/CC2 merged'
 assert '650bb787-5b8c-56cf-88fd-cdd646bb9e56' in group('U31','12')[1],'Original USB branch not restored'
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False)
 assert native==len(current)-nets==12 and len(current)==200 and nets==188
 return dict(native_opens=12,physical_opens=12,prior_groups_preserved=201,current_groups=200,nets=188,retained_attached_source_copper=19268,copper_items=19653,main_ground_pads=197,main_vled_pads=42,main_usb_pads=33,application_pads=47,charger_reference_pads=3,gauge_pads=2,cc1_pads=3,cc2_pads=3,orphan_copper=0)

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
  t=nt[row['uuid']];assert list(h['signature'](new,t))==row['signature'] and t.GetNetname() in ['USB_CC1','VLED','+3V3_USB']
  if isinstance(t,p.PCB_VIA):
   assert int(t.GetViaType())==row['via_type'];span=frozenset([t.TopLayer(),t.BottomLayer()])
   assert (row['via_type']==1 and span in outer and t.GetWidth(t.TopLayer())==300000 and t.GetDrillValue()==100000) or (row['via_type']==3 and span==frozenset([p.In2_Cu,p.In3_Cu]) and t.GetWidth(t.TopLayer())==500000 and t.GetDrillValue()==300000),'Unsupported new via'
  else:
   assert t.GetLayer() in stack and t.GetWidth()==200000 and t.GetStart()!=t.GetEnd();length+=t.GetLength()/1e6
   if t.GetNetname()=='USB_CC1':signal+=t.GetLength()/1e6
 assert abs(length-plan['conductor_mm'])<1e-8 and length<180 and abs(signal-plan['cc1_conductor_mm'])<1e-8 and signal<140
 assert contacts(old,new,added)==plan['original_contacts'],'Original finite contacts differ'
 result=connectivity(old,new,plan);result.update(exact_part_inventory=483,retired_copper=0,added_copper=385,new_tracks=367,new_outer_microvias=11,new_mechanical_cores=7,added_track_length_mm=length,cc1_track_length_mm=signal,historical_unsupported_centre_microvias=541,hole_audit=hole_audit(new,added),new_copper_clearance=new_copper_clearance(new,plan),actual_original_contacts=len(plan['original_contacts']),actual_plane_contacts=plane_contacts(old,new,plan),unchanged_source_profiles=True,exact_nonconductor_declarations=True,fabrication_release_allowed=False)
 return result
