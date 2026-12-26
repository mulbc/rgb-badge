#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reject source/part/copper faults and prove actual native disconnections."""
import argparse
import copy
import json
import math
from pathlib import Path
import runpy
import re
import shutil
import subprocess
import sys
import pcbnew as p
import routing_vbus_sense as policy

BUILD=policy.ROOT/'hardware/coupon/rev-a/build/vbus-sense-routing/faults'
CASES=['wrong-mpn','wrong-value','wrong-net','swap-pad-nets','move-r71','wrong-side','move-fixed-part','local-pad-size','wrong-field-id','retire-source','change-source-copper','wrong-original-via-type','narrow-added-track','wrong-layer-added-track','wrong-added-net','extra-track','extra-via','duplicate-track-id','duplicate-footprint','move-supply-pad','remove-supply','remove-supply-access','wrong-supply-via-type','wrong-supply-via-span','undersize-supply-via-pad','undersize-supply-via-drill','remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead','wrong-inner-via-type','undersize-inner-drill','move-inner-via-onto-access','remove-vled-restoration','lost-original-via-face']

def trial(source,name):
 plan=policy.load_plan();b=p.LoadBoard(str(source));part=b.FindFootprintByReference('R71');pads={q.GetNumber():q for q in part.Pads()};tracks={t.m_Uuid.AsString():t for t in b.GetTracks()};added={r['uuid'] for r in plan['added_copper']};held=[];leadrow=next(r for r in plan['added_copper'] if r['uuid']=='040b7e66-44b5-5772-84dc-cf46f3ba7366');supply=tracks[leadrow['uuid']];power=supply;access=next(tracks[r['uuid']] for r in plan['added_copper'] if r['via_type']==1 and r['signature'][2:6]==[33450000,8799999,'In4.Cu','B.Cu'])
 if name=='wrong-mpn':next(v for v in b.FindFootprintByReference('R6').GetFields() if v.GetName()=='MPN').SetText('ERJ2RKF1002X')
 elif name=='wrong-value':part.SetValue('2k 1%')
 elif name=='wrong-net':pads['1'].SetNetCode(b.FindNet('GND').GetNetCode())
 elif name=='swap-pad-nets':
  a,z=pads['1'].GetNetCode(),pads['2'].GetNetCode();pads['1'].SetNetCode(z);pads['2'].SetNetCode(a)
 elif name=='move-r71':part.SetPosition(part.GetPosition()+p.VECTOR2I(25000,0))
 elif name=='wrong-side':part.Flip(part.GetPosition(),p.FLIP_DIRECTION_TOP_BOTTOM)
 elif name=='move-fixed-part':
  fp=b.FindFootprintByReference('R18');fp.SetPosition(fp.GetPosition()+p.VECTOR2I(25000,0))
 elif name=='local-pad-size':pads['1'].SetSize(pads['1'].GetSize()+p.VECTOR2I(25000,0))
 elif name=='wrong-field-id':next(iter(part.GetFields())).SetUuid(p.KIID('00000000-0000-0000-0000-000000000001'))
 elif name=='retire-source':
  t=next(t for uid,t in tracks.items() if uid not in added);b.Remove(t);held.append(t)
 elif name=='change-source-copper':
  t=next(t for uid,t in tracks.items() if uid not in added and not isinstance(t,p.PCB_VIA));t.SetStart(t.GetStart()+p.VECTOR2I(25000,0))
 elif name=='wrong-original-via-type':next(t for uid,t in tracks.items() if uid not in added and isinstance(t,p.PCB_VIA) and t.GetViaType()!=p.VIATYPE_THROUGH).SetViaType(p.VIATYPE_THROUGH)
 elif name=='narrow-added-track':supply.SetWidth(120000)
 elif name=='wrong-layer-added-track':supply.SetLayer(p.F_Cu)
 elif name=='wrong-added-net':pass # Inject after SaveBoard, which repairs connected trace labels.
 elif name in ['extra-track','duplicate-track-id']:
  t=p.PCB_TRACK(b);t.SetStart(supply.GetStart() if name=='duplicate-track-id' else p.VECTOR2I(1000000,1000000));t.SetEnd(supply.GetEnd() if name=='duplicate-track-id' else p.VECTOR2I(2000000,1000000));t.SetLayer(p.B_Cu);t.SetWidth(200000);t.SetNetCode(supply.GetNetCode())
  if name=='duplicate-track-id':t.SetUuid(p.KIID(supply.m_Uuid.AsString()))
  b.Add(t)
 elif name=='extra-via':
  t=p.PCB_VIA(b);t.SetPosition(p.VECTOR2I(2000000,2000000));t.SetViaType(p.VIATYPE_MICROVIA);t.SetLayerPair(p.In4_Cu,p.B_Cu);t.SetWidth(300000);t.SetDrill(100000);t.SetNetCode(supply.GetNetCode());b.Add(t)
 elif name=='duplicate-footprint':
  duplicate=p.FOOTPRINT(part);b.Add(duplicate);held.append(duplicate)
 elif name=='wrong-supply-via-type':access.SetViaType(p.VIATYPE_BURIED)
 elif name=='wrong-supply-via-span':access.SetLayerPair(p.In1_Cu,p.In2_Cu)
 elif name=='undersize-supply-via-pad':access.SetWidth(250000)
 elif name=='undersize-supply-via-drill':access.SetDrill(75000)
 elif name in ['wrong-inner-via-type','undersize-inner-drill','move-inner-via-onto-access']:
  core=next(tracks[r['uuid']] for r in plan['added_copper'] if r['via_type']==3 and r['signature'][2:4]==[46700000,8199999])
  if name=='wrong-inner-via-type':core.SetViaType(p.VIATYPE_THROUGH)
  elif name=='undersize-inner-drill':core.SetDrill(75000)
  else:core.SetPosition(access.GetPosition())
 elif name=='remove-vled-restoration':
  uid='acb15e1a-9bc3-534b-8284-3eabd34ba007';b.Remove(tracks[uid]);held.append(tracks[uid]);p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity()
  q=next(q for q in b.FindFootprintByReference('R12').Pads() if q.GetNumber()=='1');assert len([x for x in b.GetConnectivity().GetConnectedItems(q) if isinstance(x,p.PAD)])<42
  try:policy.connectivity(p.LoadBoard(str(policy.PARENT)),b)
  except AssertionError:print('REJECTED actual VLED42 source split',flush=True);return
  raise RuntimeError('Split old VLED group accepted')
 elif name=='lost-original-via-face':
  # Rebuild an isolated historical rejection; never modify the source or candidate.
  oldplan=json.loads((policy.ROOT/'mechanical/review/vbus-sense-routing-first-plan.json').read_text());b=p.LoadBoard(str(policy.PARENT));add=runpy.run_path(str(policy.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
  for row in oldplan['added_copper']:add(b,row)
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();assert b.GetConnectivity().GetUnconnectedCount(False)==11
  out=BUILD.parent/'fault-original-via-face.kicad_pcb';p.SaveBoard(str(out),b)
  for ext in policy.PROFILES:shutil.copyfile(policy.PARENT.with_suffix(ext),out.with_suffix(ext))
  native=runpy.run_path(str(policy.ROOT/'tools/check-vbus-sense-routing.py'));report=BUILD.parent/'fault-original-via-face-drc.json';native['drc'](out,report);data=json.loads(report.read_text())
  assert any(v['type']=='via_dangling' and any(o['uuid']=='ebc4a888-5a2a-58ba-9ea3-27b260391db6' for o in v['items']) for v in data['violations'])
  try:policy.check_drc(report,out)
  except AssertionError:print('REJECTED actual original via face loss despite11 opens',flush=True);return
  raise RuntimeError('Original via face loss accepted')
 elif name in ['move-supply-pad','remove-supply','remove-supply-access','remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead']:
  if name=='move-supply-pad':pads['1'].SetPosition(p.VECTOR2I(1000000,1000000))
  elif name in ['remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead']:
   if name=='remove-inner-access':row=next(r for r in plan['added_copper'] if r['via_type']==3 and r['signature'][2:4]==[46700000,8199999])
   elif name=='remove-source-access':row=next(r for r in plan['added_copper'] if r['via_type']==1 and r['signature'][2:6]==[39300000,7250000,'In3.Cu','In4.Cu'])
   elif name=='remove-second-inner-access':row=next(r for r in plan['added_copper'] if r['via_type']==1 and r['signature'][2:6]==[33450000,8799999,'In3.Cu','In4.Cu'])
   else:row=max((r for r in plan['added_copper'] if r['signature'][0]=='track' and r['signature'][1]=='VBUS_CONNECTOR' and r['signature'][6]=='In1.Cu'),key=lambda r:math.dist(r['signature'][2:4],r['signature'][4:6]))
   o=tracks[row['uuid']];b.Remove(o);held.append(o)
  else:
   o=power if name=='remove-supply' else access if name=='remove-supply-access' else supply;b.Remove(o);held.append(o)
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity()
  def group(q):return frozenset(z.m_Uuid.AsString() for z in b.GetConnectivity().GetConnectedItems(q) if isinstance(z,p.PAD))
  q=pads['1'];otherref,otherpin=('TP32','1');other=next(z for z in b.FindFootprintByReference(otherref).Pads() if z.GetNumber()==otherpin)
  assert group(q)!=group(other),'Fault did not physically disconnect the intended terminals'
  old=p.LoadBoard(str(policy.PARENT))
  try:policy.connectivity(old,b)
  except AssertionError as error:print('REJECTED actual separate native pad groups',name,str(error),flush=True);return
  raise RuntimeError('Actual disconnection accepted: '+name)
 out=BUILD/(name+'.kicad_pcb');p.SaveBoard(str(out),b)
 if name=='wrong-added-net':
  data=out.read_text();i=data.index(leadrow['uuid']);a=data.rfind('\n\t(segment',0,i);z=data.find('\n\t)',i)+4;assert a>=0 and z>i
  block=data[a:z];altered=re.sub(r'\(net "[^"]*"\)','(net "GND")',block,count=1);assert altered!=block;out.write_text(data[:a]+altered+data[z:])
 for ext in policy.PROFILES:shutil.copyfile(source.with_suffix(ext),out.with_suffix(ext))
 try:policy.audit(out)
 except AssertionError as error:print('REJECTED',name,str(error),flush=True);return
 raise RuntimeError('Fault accepted: '+name)

def microvia_hole_control(board):
 b=p.LoadBoard(str(board));plan=policy.load_plan();nt={t.m_Uuid.AsString():t for t in b.GetTracks()};rows=[r for r in plan['added_copper'] if r['via_type']==1 and r['signature'][4:6]==['In3.Cu','In4.Cu']];assert len(rows)>=2
 first,second=[nt[r['uuid']] for r in rows[:2]];first.SetPosition(second.GetPosition()+p.VECTOR2I(300000,0));assert first.GetEffectiveHoleShape().Collide(second.GetEffectiveHoleShape(),250000)
 try:policy.hole_audit(b,{r['uuid'] for r in plan['added_copper']})
 except AssertionError as error:
  assert str(error).startswith('Unsupported or overlapping close new drill pair:')
  return dict(fault='actual-new-same-span-outer-drills-too-close',exit_code=0)
 raise RuntimeError('Actual too-close same-span outer drills accepted')


def full_pad_controls(board):
 results=[]
 for ref,pin in [('R78','2'),('PROJ_U1_3','54')]:
  b=p.LoadBoard(str(board));plan=policy.load_plan();added={r['uuid'] for r in plan['added_copper']};target=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);v=next(t for t in b.GetTracks() if t.m_Uuid.AsString() in added and isinstance(t,p.PCB_VIA) and t.GetNetname()=='VBUS_CONNECTOR' and t.IsOnLayer(p.B_Cu));v.SetPosition(target.GetPosition())
  try:policy.full_capture_clearance(b,added)
  except AssertionError as error:
   assert str(error).startswith('Full designed capture clearance:');results.append(dict(fault='full-annulus-onto-'+ref+'-'+pin,exit_code=0))
  else:raise RuntimeError('Full designed annulus collision accepted')
 return results

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,required=True);ap.add_argument('--fault',choices=CASES);args=ap.parse_args();BUILD.mkdir(parents=True,exist_ok=True)
 if args.fault:trial(args.board.resolve(),args.fault);return
 before=policy.sha(args.board);policy.audit(args.board);rows=[]
 for name in CASES:
  r=subprocess.run([sys.executable,__file__,'--board',str(args.board.resolve()),'--fault',name],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);(BUILD/(name+'.log')).write_text(r.stdout);assert r.returncode==0,r.stdout;rows.append(dict(fault=name,exit_code=0));print('Rejected:',name,flush=True)
 for name in ['omit-source-contacts','change-conductor-plan']:
  plan=copy.deepcopy(policy.load_plan())
  if name=='omit-source-contacts':plan['original_contacts']=[]
  else:plan['added_copper'][0]['signature'][2]+=25000
  try:policy.audit(args.board,plan)
  except AssertionError:rows.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('Plan fault accepted: '+name)
 original=json.loads((BUILD.parent/'current-drc.json').read_text())
 for name in ['shift-intrinsic-position','change-intrinsic-description','drop-intrinsic-finding','ignore-new-check']:
  data=copy.deepcopy(original)
  if name=='shift-intrinsic-position':data['violations'][0]['items'][0]['pos']['x']+=0.025
  elif name=='change-intrinsic-description':data['violations'][0]['description']='altered actual clearance'
  elif name=='drop-intrinsic-finding':data['violations'].pop()
  else:data['ignored_checks'].append({'key':'clearance','description':'not permitted'})
  out=BUILD/(name+'.json');out.write_text(json.dumps(data))
  try:policy.check_drc(out,args.board)
  except AssertionError:rows.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('DRC fault accepted: '+name)
 rows.extend(runpy.run_path(str(policy.ROOT/'tools/test-row2-routing-guards.py'))['hole_controls']())

 rows.append(microvia_hole_control(args.board))
 rows.extend(full_pad_controls(args.board))

 assert policy.sha(args.board)==before;policy.audit(args.board)
 (BUILD/'results.json').write_text(json.dumps(rows,indent=2)+'\n');print(str(len(rows)-8)+' fault rejections and eight shared hole controls pass.',flush=True)

if __name__=='__main__':main()
