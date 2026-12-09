# SPDX-License-Identifier: Apache-2.0
"""Frozen complete front ROW07 cell; CAD continuity, not fabrication approval."""
import copy
import json
from pathlib import Path
import runpy
import tempfile
from decimal import Decimal
from collections import Counter, defaultdict
import routing_pair09_front_cell as previous
from routing_pair01_supply import contact_catalog

ROOT=Path(__file__).resolve().parents[1]
PARENT=previous.OUTPUT
PARENT_SHA=previous.BOARD_SHA
OUTPUT=PARENT.with_name('led-pair08-front-cell-routing-trial-114mm.kicad_pcb')
PLAN=ROOT/'mechanical/review/pair08-front-endpoint-routing-plan.json'
PLAN_SHA='00bd3e079e6a7305e2af8fac78c8f94eb22587ef7cfcfed02ce5ad351e832bbe'
BOARD_SHA='4110fe9ea0e9cb35def1ebdff1c0707c67b9c020be7881ea8c26762b34edd8aa'
BUILD=ROOT/'hardware/coupon/rev-a/build/pair08-front-cell-routing'
sha=previous.sha
helper=previous.helper
components=previous.components
hole_audit=previous.hole_audit
PROFILES=previous.PROFILES
serialized_copper=previous.serialized_copper
fixed_structure=previous.fixed_structure

def load_plan():
 assert sha(PARENT)==PARENT_SHA and sha(PLAN)==PLAN_SHA,'Frozen parent/plan changed'
 plan=json.loads(PLAN.read_text())
 assert plan['source_sha256']==PARENT_SHA and plan['profiles']==PROFILES
 assert plan['selected'] is False and plan['fabrication_release_allowed'] is False
 assert Counter(r['via_type'] for r in plan['added_copper'])=={None:47,1:4}
 assert len(plan['retired_copper'])==126 and len(plan['added_copper'])==51
 assert plan['expected_native_opens']==plan['expected_physical_opens']==16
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
 assert aa.keys()==bb.keys() and len(original)==205 and len(oa)==19230
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid'] for r in plan['added_copper']}
 lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
 for g,(uid,cu) in original.items():
  ng,nc=lookup[uid];assert g<=ng,'Original group split: '+aa[uid].GetNetname()
  assert cu-retired<=nc,'Retained attached source Cu lost: '+aa[uid].GetNetname()
 assert retired<=oa and added<=na and len(na)==len(list(new.GetTracks()))==19155,'Orphan or unexpected Cu'
 def group(ref,pin):
  q=next(q for q in new.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin)
  return lookup[q.m_Uuid.AsString()][0]
 assert group('C71','2')==group('PAIR08','1')==group('R29','2') and len(group('C71','2'))==197
 assert group('R18','1')==group('PAIR08','4')==group('R13','1') and len(group('R18','1'))==42
 assert group('PAIR08','5')==group('R13','2') and len(group('R13','2'))==4
 assert group('PAIR08','2')==group('R29','1')==group('U2','4') and len(group('U2','4'))==3
 assert len(group('PAIR08','3'))==18 and len(group('U31','12'))==32
 nets=len({q.GetNetname() for q in bb.values()});native=new.GetConnectivity().GetUnconnectedCount(False)
 assert native==len(current)-nets==16 and nets==188 and len(current)==204
 return dict(native_opens=native,physical_opens=16,current_groups=204,net_count=188,prior_groups_preserved=205,retained_attached_source_copper=19104,main_ground_pads=197,main_vled_pads=42,main_usb_pads=32,row_pads=18,selector_pads=3,gate_pads=4,orphan_copper=0)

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
 for ref in ['PAIR08','R13','R29']:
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
   pose=plan['poses'][ref];assert a.GetLayer()==p.B_Cu and pose['flip']=='left-right'
   e.Flip(e.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);e.SetOrientationDegrees(pose['orientation_degrees']);e.SetPosition(p.VECTOR2I(*pose['position_iu']))
  assert (e.GetLayer(),list(e.GetPosition()),e.GetOrientationDegrees()%360)==(z.GetLayer(),list(z.GetPosition()),z.GetOrientationDegrees()%360),'Unexpected part pose: '+ref
  assert sorted(h['local_pad_signature'](q) for q in e.Pads())==sorted(h['local_pad_signature'](q) for q in z.Pads()),'Local package/pin changed: '+ref
  ap={q.m_Uuid.AsString():q for q in a.Pads()};zp={q.m_Uuid.AsString():q for q in z.Pads()};assert ap.keys()==zp.keys()
  for uid,q in ap.items():
   x,y=q.GetPosition();pos=[103300000-y,96350000-x] if ref=='PAIR08' else [131250000-x,12850000+y] if ref=='R13' else [131850000-x,7150000+y] if ref=='R29' else [x,y]
   assert list(zp[uid].GetPosition())==pos,'Independent absolute pin transform: '+ref
 # Exact serialized comparison covers every fixed declaration, and all package
 # graphics, models, fields and pad primitives after the specified native poses.
 with tempfile.TemporaryDirectory(prefix='rgb-front-cell-expected-') as tmp:
  target=Path(tmp)/'expected.kicad_pcb';p.SaveBoard(str(target),expected)
  assert previous.fixed_structure(target)==previous.fixed_structure(path),'Non-conductor declaration or package geometry changed'
 for ext,digest in PROFILES.items():assert sha(Path(path).with_suffix(ext))==digest and PARENT.with_suffix(ext).read_bytes()==Path(path).with_suffix(ext).read_bytes()
 ot={o.m_Uuid.AsString():o for o in old.GetTracks()};nt={o.m_Uuid.AsString():o for o in new.GetTracks()}
 retired={r['uuid'] for r in plan['retired_copper']};added={r['uuid']:r for r in plan['added_copper']}
 assert len(ot)==19230 and len(nt)==19155 and ot.keys()-nt.keys()==retired and nt.keys()-ot.keys()==added.keys()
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
 assert contacts==plan['original_contacts'] and external==plan['outside_contacts'],'Original contact catalogue differs'
 source_ports={};source_plane_contacts=[]
 objects=[o for uid,o in ot.items() if uid not in retired]+[q for fp in old.GetFootprints() if fp.GetReference() not in plan['poses'] for q in fp.Pads()]
 for net in ['VLED','ROW_07_A','ROW_SEL_07']:
  ports=set()
  for row in plan['added_copper']:
   if row['signature'][1]!=net:continue
   o=nt[row['uuid']]
   for port in objects:
    if port.GetNetname()!=net:continue
    if any(o.IsOnLayer(l) and port.IsOnLayer(l) and o.GetEffectiveShape(l).Collide(port.GetEffectiveShape(l),0) for l in stack):ports.add(port.m_Uuid.AsString())
  if not ports and net=='VLED':
   from routing_zone_targets import connected_polygons
   anchor=next(q for q in old.FindFootprintByReference('R18').Pads() if q.GetNumber()=='1')
   reached={q.m_Uuid.AsString() for q in old.GetConnectivity().GetConnectedItems(anchor)}|{anchor.m_Uuid.AsString()}
   current_objects={o.m_Uuid.AsString():o for o in list(new.GetTracks())+[q for fp in new.GetFootprints() for q in fp.Pads()]}
   current_zones={z.m_Uuid.AsString():z for z in new.Zones()}
   for layer,unit,zid,polygon,_ in connected_polygons(old,anchor):
    source_witness=next((o for o in objects if o.m_Uuid.AsString() in reached and o.IsOnLayer(layer) and unit.Collide(o.GetEffectiveShape(layer),0)),None)
    if source_witness is None:continue
    uid=source_witness.m_Uuid.AsString();filled=current_zones[zid].GetFilledPolysList(layer)
    for row in plan['added_copper']:
     o=nt[row['uuid']]
     if o.GetNetname()!=net or not o.IsOnLayer(layer) or not unit.Collide(o.GetEffectiveShape(layer),0):continue
     for i in range(filled.OutlineCount()):
      actual=filled.UnitSet(i)
      if actual.Collide(o.GetEffectiveShape(layer),0) and actual.Collide(current_objects[uid].GetEffectiveShape(layer),0):
       source_plane_contacts.append(dict(zone_uuid=zid,layer=new.GetLayerName(layer),source_polygon=polygon,current_polygon=i,source_witness_uuid=uid,new_copper_uuid=row['uuid']))
       ports.add('filled:'+zid+':'+uid)
  assert ports,'Actual original source contact lost: '+net
  source_ports[net]=sorted(ports)
 centres=[o for o in new.GetTracks() if isinstance(o,p.PCB_VIA) and o.GetViaType()==p.VIATYPE_MICROVIA and {o.TopLayer(),o.BottomLayer()}=={p.In2_Cu,p.In3_Cu}]
 assert len(centres)==542,'Historical unsupported centre count differs'
 result=connectivity(old,new,plan)
 result.update(actual_retained_source_ports=source_ports,actual_source_plane_contacts=source_plane_contacts,front_courtyards=front_courtyards(new),new_copper_clearance=new_copper_clearance(new,plan),hole_audit=hole_audit(new,set(added)),retired_copper=126,added_copper=51,exact_part_inventory=483,historical_unsupported_centre_microvias=542,unchanged_source_profiles=True,exact_nonconductor_declarations=True,fabrication_release_allowed=False)
 return result

def check_drc(path,board):
 import pcbnew as p
 old=p.LoadBoard(str(PARENT));new=p.LoadBoard(str(board));a=old.FindFootprintByReference('PAIR08');z=new.FindFootprintByReference('PAIR08')
 assert a.GetLayer()==p.B_Cu and z.GetLayer()==p.F_Cu and list(z.GetPosition())==[86800000,16600000] and z.GetOrientationDegrees()%360==270
 op={q.m_Uuid.AsString():q for q in a.Pads()};np={q.m_Uuid.AsString():q for q in z.Pads()};actual=json.loads(Path(path).read_text());normalized=copy.deepcopy(actual);count=0
 for finding in normalized['violations']:
  touched=[v for v in finding['items'] if v['uuid'] in op]
  if not touched:continue
  assert finding['type']=='clearance' and len(finding['items'])==len(touched)==2,'External finding cannot normalize'
  for item in touched:
   uid=item['uuid'];x,y=op[uid].GetPosition();pos=[103300000-y,96350000-x]
   assert list(np[uid].GetPosition())==pos and item['pos']==dict(zip(['x','y'],[v/1e6 for v in pos]))
   assert item['description'].endswith('of PAIR08 on F.Cu')
   item['description']=item['description'][:-4]+'B.Cu';item['pos']=dict(zip(['x','y'],[v/1e6 for v in op[uid].GetPosition()]));count+=1
 assert count==12 and len(actual['violations'])==104,'New or missing DRC finding'
 with tempfile.TemporaryDirectory(prefix='rgb-front-cell-drc-') as tmp:
  target=Path(tmp)/'normalized.json';target.write_text(json.dumps(normalized));previous.check_drc(target,PARENT)
