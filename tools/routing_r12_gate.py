# SPDX-License-Identifier: Apache-2.0
"""Frozen R12 pull-up locality; CAD continuity only."""
import json,runpy,tempfile
from pathlib import Path
from decimal import Decimal
import routing_pair07_supply as previous
from routing_pair01_supply import contact_catalog
ROOT=Path(__file__).resolve().parents[1]
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-r12-gate-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/r12-gate-clean-plan.json'
PLAN_SHA='c94351239fcf831e9655389e1ea3d521077da00a7c395550592a71ea080a0a93'
BOARD_SHA='4db2f9aaeae8bffb0bf4a45946a0ae8c7b59a8f256ab964cb46d4148c8dabf0c'
BUILD=ROOT/'hardware/coupon/rev-a/build/r12-gate-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper
fixed_structure=previous.fixed_structure

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen source/plan changed'
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['selected'] is False and plan['fabrication_release_allowed'] is False
 assert plan['poses']=={'R12':dict(position_iu=[75900000,12800000],orientation_degrees=0,layer='B.Cu')}
 assert len(plan['retired_copper'])==3 and len(plan['added_copper'])==1 and plan['expected_native_opens']==plan['expected_physical_opens']==18
 return plan

def serialized_ledger(path,plan):
 old,new=serialized_copper(PARENT),serialized_copper(path);retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid']:r for r in plan['added_copper']}
 assert old.keys()-new.keys()==retired and new.keys()-old.keys()==added.keys(),'Raw Cu inventory differs'
 for uid in old.keys()&new.keys():assert old[uid]==new[uid],'Raw retained source Cu changed: '+uid
 def iu(v):
  n=Decimal(v)*1000000;assert n==n.to_integral_value();return int(n)
 for uid,row in added.items():
  n=new[uid];a={v[0]:v[1:] for v in n[1:] if isinstance(v,list)};assert n[0]=='segment' and len(n)==7 and set(a)=={'start','end','width','layer','net','uuid'}
  assert ['track',a['net'][0],*map(iu,a['start']),*map(iu,a['end']),a['layer'][0],iu(a['width'][0])]==row['signature']

def connectivity(old,new,plan=None):
 plan=load_plan() if plan is None else plan;aa,original,oa=components(old);bb,current,na=components(new);assert aa.keys()==bb.keys() and len(original)==207 and len(oa)==19478
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid'] for r in plan['added_copper']};table={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  assert g<=table[uid][0],'Original group split: '+aa[uid].GetNetname();assert cu-retired<=table[uid][1],'Retained attached Cu lost'
 assert retired<=oa and added<=na and len(na)==len(list(new.GetTracks()))==19476,'Orphan or unexpected Cu'
 def group(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return table[q.m_Uuid.AsString()][0]
 assert group('R12','1')==group('R18','1')==group('PAIR07','4') and len(group('R18','1'))==41
 assert group('R12','2')==group('PAIR07','5') and len(group('R12','2'))==4
 for ref,pin,n in [('C71','2',197),('U31','12',32),('PAIR05','3',18),('PAIR05','2',3),('PAIR05','5',4)]:assert len(group(ref,pin))==n
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False);assert native==len(current)-nets==18 and len(current)==206 and nets==188
 return dict(native_opens=18,physical_opens=18,current_groups=206,prior_groups_preserved=207,net_count=188,retained_attached_source_copper=19475,main_ground_pads=197,main_vled_pads=41,main_usb_pads=32,gate_pads=4,orphan_copper=0)

def bottom_courtyards(board):
 import pcbnew as p
 geometry=runpy.run_path(str(ROOT/'tools/screen-converter-inductor-locality.py'))['geometry']
 def poly(fp):
  fp.BuildCourtyardCaches();z=fp.GetCourtyard(p.B_CrtYd);assert z.OutlineCount()==1 and z.HoleCount(0)==0;ch=z.COutline(0);pts=[tuple(ch.CPoint(i)) for i in range(ch.PointCount())];assert geometry.convex(pts);return pts
 fp=board.FindFootprintByReference('R12');own=poly(fp);checked=0
 for other in board.GetFootprints():
  if other.GetLayer()==p.B_Cu and other.GetReference()!='R12':assert not geometry.intersects(own,poly(other)),'B courtyard collision: '+other.GetReference();checked+=1
 return dict(checked_other_bottom_parts=checked,overlaps=0,moved_parts=1)

def audit(path,plan=None):
 import pcbnew as p
 plan=load_plan() if plan is None else plan;assert plan==load_plan();serialized_ledger(path,plan)
 old,new=(p.LoadBoard(str(q)) for q in [PARENT,path]);expected=p.LoadBoard(str(PARENT));h=helper();aa={f.GetReference():f for f in old.GetFootprints()};bb={f.GetReference():f for f in new.GetFootprints()};assert aa.keys()==bb.keys() and len(aa)==len(list(new.GetFootprints()))==483
 fields=lambda f:sorted((v.GetName(),v.GetText(),v.m_Uuid.AsString()) for v in f.GetFields())
 for ref,a in aa.items():
  z=bb[ref];e=expected.FindFootprintByReference(ref);assert (a.m_Uuid.AsString(),a.GetFPIDAsString(),a.GetValue(),fields(a))==(z.m_Uuid.AsString(),z.GetFPIDAsString(),z.GetValue(),fields(z)),'Part identity/field changed: '+ref
  if ref=='R12':
   assert a.GetField('MPN').GetText()=='ERJ2RKF1001X' and a.GetValue()=='1k 1%' and a.GetLayer()==p.B_Cu and list(a.GetPosition())==[42250000,5750000] and a.GetOrientationDegrees()%360==180
   e.SetOrientationDegrees(0);e.SetPosition(p.VECTOR2I(75900000,12800000))
  assert (e.GetLayer(),list(e.GetPosition()),e.GetOrientationDegrees()%360)==(z.GetLayer(),list(z.GetPosition()),z.GetOrientationDegrees()%360),'Unexpected pose: '+ref
  assert sorted(h['local_pad_signature'](q) for q in e.Pads())==sorted(h['local_pad_signature'](q) for q in z.Pads()),'Local package/pin changed: '+ref
  ap={q.m_Uuid.AsString():q for q in a.Pads()};zp={q.m_Uuid.AsString():q for q in z.Pads()};assert ap.keys()==zp.keys()
  for uid,q in ap.items():
   x,y=q.GetPosition();assert list(zp[uid].GetPosition())==([118150000-x,18550000-y] if ref=='R12' else [x,y]),'Independent pin transform: '+ref
 with tempfile.TemporaryDirectory(prefix='rgb-r12-expected-') as tmp:
  out=Path(tmp)/'expected.kicad_pcb';p.SaveBoard(str(out),expected);assert fixed_structure(out)==fixed_structure(path),'Non-conductor or package declaration changed'
 for ext,digest in PROFILES.items():assert sha(Path(path).with_suffix(ext))==digest and PARENT.with_suffix(ext).read_bytes()==Path(path).with_suffix(ext).read_bytes()
 ot={t.m_Uuid.AsString():t for t in old.GetTracks()};nt={t.m_Uuid.AsString():t for t in new.GetTracks()};retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid'] for r in plan['added_copper']};assert len(ot)==19478 and len(nt)==19476 and ot.keys()-nt.keys()==retired and nt.keys()-ot.keys()==added
 for row in plan['retired_copper']:
  t=ot[row['uuid']];assert list(h['signature'](old,t))==row['signature'] and (int(t.GetViaType()) if isinstance(t,p.PCB_VIA) else None)==row['via_type']
 for uid in ot.keys()&nt.keys():
  assert h['signature'](old,ot[uid])==h['signature'](new,nt[uid])
  if isinstance(ot[uid],p.PCB_VIA):assert ot[uid].GetViaType()==nt[uid].GetViaType()
 row=plan['added_copper'][0];t=nt[row['uuid']];assert list(h['signature'](new,t))==row['signature'] and not isinstance(t,p.PCB_VIA) and row['via_type'] is None and t.GetLayer()==p.B_Cu and t.GetWidth()==200000 and t.GetLength()<=5000000
 assert contact_catalog(old,retired)==plan['source_retirement_contacts'],'Original source contacts differ'
 row=plan['retained_overlap_track'];long=ot[row['uuid']];assert list(h['signature'](old,long))==row['signature'] and row['uuid'] in nt
 short=ot['2372d8bf-5587-53ee-90ab-67d251dd0cf6'];assert short.GetLayer()==long.GetLayer()==p.In3_Cu and short.GetNetCode()==long.GetNetCode() and short.GetWidth()==long.GetWidth()==200000
 ax,ay=long.GetStart();bx,by=long.GetEnd();dx,dy=bx-ax,by-ay
 for point in [short.GetStart(),short.GetEnd()]:
  x,y=point;assert dx*(y-ay)-dy*(x-ax)==0 and 0<=(x-ax)*dx+(y-ay)*dy<=dx*dx+dy*dy,'Redundant spur not contained in retained track'
 assert plan['exact_same_width_collinear_capsule_subset'] is True

 fp=new.FindFootprintByReference('R12');q=next(q for q in fp.Pads() if q.GetNumber()=='1');port=nt[plan['retained_power_contact_uuid']];assert q.GetNetCode()==port.GetNetCode() and q.GetEffectiveShape(p.B_Cu).Collide(port.GetEffectiveShape(p.B_Cu),0),'Actual retained power contact lost'
 target=max((q for q in new.FindFootprintByReference('PAIR07').Pads() if q.GetNumber()=='6'),key=lambda q:q.GetSize().x*q.GetSize().y);assert t.GetNetCode()==target.GetNetCode() and t.GetEffectiveShape(p.B_Cu).Collide(target.GetEffectiveShape(p.B_Cu),0),'Actual gate body contact lost'
 centres=[t for t in new.GetTracks() if isinstance(t,p.PCB_VIA) and t.GetViaType()==p.VIATYPE_MICROVIA and {t.TopLayer(),t.BottomLayer()}=={p.In2_Cu,p.In3_Cu}];assert len(centres)==550
 result=connectivity(old,new,plan);result.update(exact_part_inventory=483,retired_copper=3,added_copper=1,new_holes=0,bottom_courtyards=bottom_courtyards(new),new_copper_clearance=previous.previous.new_copper_clearance(new,plan),hole_audit=hole_audit(new,added),historical_unsupported_centre_microvias=550,exact_nonconductor_declarations=True,unchanged_profiles=True,fabrication_release_allowed=False);return result

def check_drc(path,board):return previous.check_drc(path,board)
