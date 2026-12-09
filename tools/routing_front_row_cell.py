# SPDX-License-Identifier: Apache-2.0
"""Frozen complete front ROW04 cell; CAD continuity, not fabrication approval."""
import copy
import json
from pathlib import Path
import runpy
import tempfile
from decimal import Decimal
from collections import Counter, defaultdict
import routing_pair03_supply as previous
from routing_pair01_supply import contact_catalog

ROOT=Path(__file__).resolve().parents[1]
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-front-row-cell-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/front-row-cell-routing-plan.json'
PLAN_SHA='8e5bebfbb8971488d11b39d374641f9c2f275136cb5baa1fb63fabf50b871d77'
BOARD_SHA='8ca8973d57861df767efb6a6074d0f5d1b93e22daf4ccf5e9e859211998fb78d'
BUILD=ROOT/'hardware/coupon/rev-a/build/front-row-cell-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen parent/plan changed'
 plan=json.loads(PLAN.read_text())
 assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['selected'] is False and plan['fabrication_release_allowed'] is False
 assert Counter(r['role'] for r in plan['added_copper'])==dict(fixed=10,row=50,selector=106,supply_bridge=53)
 assert len(plan['retired_copper'])==111 and len(plan['added_copper'])==219
 assert plan['expected_native_opens']==plan['expected_physical_opens']==20
 return plan

def serialized_ledger(path,plan):
 old,new=serialized_copper(PARENT),serialized_copper(path)
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid']:r for r in plan['added_copper']}
 assert old.keys()-new.keys()==retired and new.keys()-old.keys()==added.keys(),'Raw Cu inventory differs'
 for uid in old.keys()&new.keys():assert old[uid]==new[uid],'Raw retained Cu changed: '+uid
 def iu(v):
  n=Decimal(v)*1000000;assert n==n.to_integral_value();return int(n)
 for uid,row in added.items():
  node=new[uid];attrs={v[0]:v[1:] for v in node[1:] if isinstance(v,list)};s=row['signature']
  if s[0]=='track':
   assert node[0]=='segment' and len(node)==7 and set(attrs)=={'start','end','width','layer','net','uuid'}
   actual=['track',attrs['net'][0],*map(iu,attrs['start']),*map(iu,attrs['end']),attrs['layer'][0],iu(attrs['width'][0])]
  else:
   assert node[:2]==['via','micro' if row['via_type']==1 else 'buried'] and len(node)==8
   assert set(attrs)=={'at','size','drill','layers','net','uuid'}
   actual=['via',attrs['net'][0],*map(iu,attrs['at']),*attrs['layers'],iu(attrs['size'][0]),iu(attrs['drill'][0])]
  assert actual==s,'Raw new conductor differs: '+uid

def connectivity(old,new,plan=None):
 plan=load_plan() if plan is None else plan
 aa,original,oa=components(old);bb,current,na=components(new)
 assert aa.keys()==bb.keys() and len(original)==210 and len(oa)==19367
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid'] for r in plan['added_copper']}
 lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  ng,nc=lookup[uid];assert g<=ng,'Original group split: '+aa[uid].GetNetname()
  assert cu-retired<=nc,'Retained attached source Cu lost: '+aa[uid].GetNetname()
 assert retired<=oa and added<=na and len(na)==len(list(new.GetTracks()))==19475,'Orphan or unexpected Cu'
 def group(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin)
  return lookup[q.m_Uuid.AsString()][0]
 assert group('C71','2')==group('PAIR05','1')==group('R26','2') and len(group('C71','2'))==197
 assert group('R18','1')==group('PAIR05','4')==group('R10','1') and len(group('R18','1'))==40
 assert group('PAIR05','5')==group('R10','2') and len(group('R10','2'))==4
 assert group('PAIR05','2')==group('R26','1')==group('U2','7') and len(group('U2','7'))==3
 assert len(group('PAIR05','3'))==18 and len(group('U31','12'))==32
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False)
 assert native==len(current)-nets==20 and nets==188 and len(current)==208
 return dict(native_opens=native,physical_opens=20,current_groups=208,net_count=188,prior_groups_preserved=210,retained_attached_source_copper=19256,main_ground_pads=197,main_vled_pads=40,main_usb_pads=32,row_pads=18,selector_pads=3,gate_pads=4,orphan_copper=0)

def front_courtyards(board):
 import pcbnew as p
 geometry=runpy.run_path(str(ROOT/'tools/screen-converter-inductor-locality.py'))['geometry']
 def polygon(fp):
  fp.BuildCourtyardCaches();poly=fp.GetCourtyard(p.F_CrtYd)
  assert poly.OutlineCount()==1 and poly.HoleCount(0)==0
  ch=poly.COutline(0);points=[tuple(ch.CPoint(i)) for i in range(ch.PointCount())]
  assert geometry.convex(points);return points
 front={fp.GetReference():fp for fp in board.GetFootprints() if fp.GetLayer()==p.F_Cu}
 shapes={ref:polygon(fp) for ref,fp in front.items()}
 for ref in ['PAIR05','R10','R26']:
  for other,shape in shapes.items():
   if other!=ref:assert not geometry.intersects(shapes[ref],shape),'Front courtyard collision: '+ref+'/'+other
 return dict(checked_front_parts=len(front),moved_parts=3,overlaps=0)

def new_copper_clearance(board,plan):
 import pcbnew as p
 layers=list(board.GetEnabledLayers().CuStack());bins=defaultdict(dict)
 objects=list(board.GetTracks())+[q for fp in board.GetFootprints() for q in fp.Pads()]
 added={r['uuid'] for r in plan['added_copper']}
 def cells(box):return [(x,y) for x in range(box.GetX()//1000000,box.GetRight()//1000000+1) for y in range(box.GetY()//1000000,box.GetBottom()//1000000+1)]
 for o in objects:
  box=o.GetBoundingBox();box.Inflate(200000)
  for l in layers:
   if o.IsOnLayer(l):
    for c in cells(box):bins[(l,*c)][o.m_Uuid.AsString()]=o
 checked=0
 for o in objects:
  moved=isinstance(o,p.PAD) and o.GetParentFootprint().GetReference() in plan['poses']
  if o.m_Uuid.AsString() not in added and not moved:continue
  checked+=1
  for l in layers:
   if not o.IsOnLayer(l):continue
   for z in {u:z for c in cells(o.GetBoundingBox()) for u,z in bins[(l,*c)].items()}.values():
    if o.GetNetCode()==z.GetNetCode() or o.m_Uuid==z.m_Uuid:continue
    if isinstance(o,p.PAD) and isinstance(z,p.PAD) and o.GetParentFootprint().m_Uuid==z.GetParentFootprint().m_Uuid:continue
    assert not o.GetEffectiveShape(l).Collide(z.GetEffectiveShape(l),199990),'New external Cu clearance: '+o.m_Uuid.AsString()+'/'+z.m_Uuid.AsString()
 return dict(checked_new_conductors_and_moved_pads=checked,ordinary_clearance_mm=.2,numerical_collision_threshold_iu=199990)

def audit(path,plan=None):
 import pcbnew as p
 plan=load_plan() if plan is None else plan;assert plan==load_plan()
 serialized_ledger(path,plan);old,new=(p.LoadBoard(str(x)) for x in [PARENT,path]);h=helper()
 aa={fp.GetReference():fp for fp in old.GetFootprints()};bb={fp.GetReference():fp for fp in new.GetFootprints()}
 assert aa.keys()==bb.keys() and len(aa)==len(list(new.GetFootprints()))==483
 expected=p.LoadBoard(str(PARENT))
 fields=lambda fp:sorted((v.GetName(),v.GetText(),v.m_Uuid.AsString()) for v in fp.GetFields())
 for ref,a in aa.items():
  z=bb[ref];e=expected.FindFootprintByReference(ref)
  assert (a.m_Uuid.AsString(),a.GetFPIDAsString(),a.GetValue(),fields(a))==(z.m_Uuid.AsString(),z.GetFPIDAsString(),z.GetValue(),fields(z)),'Part identity/field changed: '+ref
  if ref in plan['poses']:
   pose=plan['poses'][ref];assert a.GetLayer()==p.B_Cu and pose['flip']=='top-bottom'
   e.Flip(e.GetPosition(),p.FLIP_DIRECTION_TOP_BOTTOM);e.SetOrientationDegrees(pose['orientation_degrees']);e.SetPosition(p.VECTOR2I(*pose['position_iu']))
  assert (e.GetLayer(),list(e.GetPosition()),e.GetOrientationDegrees()%360)==(z.GetLayer(),list(z.GetPosition()),z.GetOrientationDegrees()%360),'Unexpected part pose: '+ref
  assert sorted(h['local_pad_signature'](q) for q in e.Pads())==sorted(h['local_pad_signature'](q) for q in z.Pads()),'Local package/pin changed: '+ref
  ap={q.m_Uuid.AsString():q for q in a.Pads()};zp={q.m_Uuid.AsString():q for q in z.Pads()};assert ap.keys()==zp.keys()
  for uid,q in ap.items():
   x,y=q.GetPosition();pos=[94650000-y,88850000-x] if ref=='PAIR05' else [130350000-x,10850000+y] if ref=='R10' else [120950000-x,3650000+y] if ref=='R26' else [x,y]
   assert list(zp[uid].GetPosition())==pos,'Independent absolute pin transform: '+ref
 # Exact serialized comparison covers every fixed declaration, and all package
 # graphics, models, fields and pad primitives after the specified native poses.
 with tempfile.TemporaryDirectory(prefix='rgb-front-cell-expected-') as tmp:
  target=Path(tmp)/'expected.kicad_pcb';p.SaveBoard(str(target),expected)
  assert previous.fixed_structure(target)==previous.fixed_structure(path),'Non-conductor declaration or package geometry changed'
 for ext,digest in PROFILES.items():assert sha(Path(path).with_suffix(ext))==digest and PARENT.with_suffix(ext).read_bytes()==Path(path).with_suffix(ext).read_bytes()
 ot={o.m_Uuid.AsString():o for o in old.GetTracks()};nt={o.m_Uuid.AsString():o for o in new.GetTracks()}
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid']:r for r in plan['added_copper']}
 assert len(ot)==19367 and len(nt)==19475 and ot.keys()-nt.keys()==retired and nt.keys()-ot.keys()==added.keys()
 for row in plan['retired_copper']:
  o=ot[row['uuid']];assert list(h['signature'](old,o))==row['signature'] and (int(o.GetViaType()) if isinstance(o,p.PCB_VIA) else None)==row['via_type']
 for uid in ot.keys()&nt.keys():
  assert h['signature'](old,ot[uid])==h['signature'](new,nt[uid]),'Source Cu geometry changed'
  if isinstance(ot[uid],p.PCB_VIA):assert ot[uid].GetViaType()==nt[uid].GetViaType()
 stack=list(new.GetEnabledLayers().CuStack());outer={frozenset(z) for z in zip(stack,stack[1:]) if set(z)!={p.In2_Cu,p.In3_Cu}}
 for uid,row in added.items():
  o=nt[uid];assert list(h['signature'](new,o))==row['signature'] and (int(o.GetViaType()) if isinstance(o,p.PCB_VIA) else None)==row['via_type']
  if isinstance(o,p.PCB_VIA):
   span=frozenset([o.TopLayer(),o.BottomLayer()]);dims=(o.GetWidth(o.TopLayer()),o.GetDrillValue())
   assert (o.GetViaType()==p.VIATYPE_MICROVIA and span in outer and dims==(300000,100000)) or (o.GetViaType()==p.VIATYPE_BURIED and span==frozenset([p.In2_Cu,p.In3_Cu]) and dims==(500000,300000)),'Unsupported new hole profile'
  else:assert o.GetWidth()==200000
 contacts=contact_catalog(old,retired)
 external={uid:{layer:dict(copper_and_pads=[o for o in value['copper_and_pads'] if o['uuid'] not in retired],filled_polygons=value['filled_polygons']) for layer,value in rows.items()} for uid,rows in contacts.items()}
 assert external==plan['source_retirement_external_contacts'],'Original outside contact catalog differs'
 for role,uid in [('row','642e420b-6171-523e-af5e-ae5a512f8a23'),('selector','7c230c90-28aa-5a4c-a462-1ff328f288fd'),('supply_bridge','8bbc753f-db3f-562a-8d2d-1a111a3f40ec'),('supply_bridge','6724c16a-4a08-59bf-9ea9-927ad3bfd2b6')]:
  port=nt[uid];assert any(any(port.IsOnLayer(l) and nt[r['uuid']].IsOnLayer(l) and port.GetEffectiveShape(l).Collide(nt[r['uuid']].GetEffectiveShape(l),0) for l in stack) for r in plan['added_copper'] if r['role']==role),'Real retained port contact lost: '+role
 centres=[o for o in new.GetTracks() if isinstance(o,p.PCB_VIA) and o.GetViaType()==p.VIATYPE_MICROVIA and {o.TopLayer(),o.BottomLayer()}=={p.In2_Cu,p.In3_Cu}]
 assert len(centres)==550,'Historical unsupported centre count differs'
 result=connectivity(old,new,plan)
 result.update(front_courtyards=front_courtyards(new),new_copper_clearance=new_copper_clearance(new,plan),hole_audit=hole_audit(new,set(added)),retired_copper=111,added_copper=219,exact_part_inventory=483,historical_unsupported_centre_microvias=550,unchanged_source_profiles=True,exact_nonconductor_declarations=True,fabrication_release_allowed=False)
 return result

def check_drc(path,board):
 import pcbnew as p
 old=p.LoadBoard(str(PARENT));new=p.LoadBoard(str(board));a=old.FindFootprintByReference('PAIR05');z=new.FindFootprintByReference('PAIR05')
 assert a.GetLayer()==p.B_Cu and z.GetLayer()==p.F_Cu and list(z.GetPosition())==[83400000,13100000] and z.GetOrientationDegrees()%360==270
 op={q.m_Uuid.AsString():q for q in a.Pads()};np={q.m_Uuid.AsString():q for q in z.Pads()};actual=json.loads(Path(path).read_text());normalized=copy.deepcopy(actual);count=0
 for finding in normalized['violations']:
  touched=[v for v in finding['items'] if v['uuid'] in op]
  if not touched:continue
  assert finding['type']=='clearance' and len(finding['items'])==len(touched)==2,'External finding cannot normalize'
  for item in touched:
   uid=item['uuid'];x,y=op[uid].GetPosition();pos=[94650000-y,88850000-x]
   assert list(np[uid].GetPosition())==pos and item['pos']==dict(zip(['x','y'],[v/1e6 for v in pos]))
   assert item['description'].endswith('of PAIR05 on F.Cu')
   item['description']=item['description'][:-4]+'B.Cu';item['pos']=dict(zip(['x','y'],[v/1e6 for v in op[uid].GetPosition()]));count+=1
 assert count==12 and len(actual['violations'])==104,'New or missing DRC finding'
 with tempfile.TemporaryDirectory(prefix='rgb-front-cell-drc-') as tmp:
  target=Path(tmp)/'normalized.json';target.write_text(json.dumps(normalized));previous.check_drc(target,PARENT)
