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
import routing_usb_cc1 as policy

BUILD=policy.ROOT/'hardware/coupon/rev-a/build/usb-cc1-routing/faults'
CASES=['wrong-mpn','wrong-value','wrong-net','swap-pad-nets','move-u31','wrong-side','move-fixed-part','local-pad-size','wrong-field-id','retire-source','change-source-copper','wrong-original-via-type','narrow-added-track','wrong-layer-added-track','wrong-added-net','extra-track','extra-via','duplicate-track-id','duplicate-footprint','move-supply-pad','remove-supply','remove-supply-access','wrong-supply-via-type','wrong-supply-via-span','undersize-supply-via-pad','undersize-supply-via-drill','remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead','wrong-inner-via-type','undersize-inner-drill','move-inner-via-onto-access','remove-vled-restoration','remove-usb-restoration','orphan-original-usb-branch']

def trial(source,name):
 plan=policy.load_plan();b=p.LoadBoard(str(source));part=b.FindFootprintByReference('U31');pads={q.GetNumber():q for q in part.Pads()};tracks={t.m_Uuid.AsString():t for t in b.GetTracks()};added={r['uuid'] for r in plan['added_copper']};held=[];leadrow=max((r for r in plan['added_copper'] if r['signature'][0]=='track' and r['signature'][1]=='USB_CC1' and r['signature'][6]=='B.Cu'),key=lambda r:math.dist(r['signature'][2:4],r['signature'][4:6]));supply=tracks[leadrow['uuid']];power=supply;access=next(tracks[r['uuid']] for r in plan['added_copper'] if r['signature'][0]=='via' and r['signature'][2:6]==[27250000,23900000,'In4.Cu','B.Cu'])
 if name=='wrong-mpn':next(v for v in b.FindFootprintByReference('R6').GetFields() if v.GetName()=='MPN').SetText('ERJ2RKF1002X')
 elif name=='wrong-value':part.SetValue('2k 1%')
 elif name=='wrong-net':pads['1'].SetNetCode(b.FindNet('GND').GetNetCode())
 elif name=='swap-pad-nets':
  a,z=pads['1'].GetNetCode(),pads['2'].GetNetCode();pads['1'].SetNetCode(z);pads['2'].SetNetCode(a)
 elif name=='move-u31':part.SetPosition(part.GetPosition()+p.VECTOR2I(25000,0))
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
  core=next(tracks[r['uuid']] for r in plan['added_copper'] if r['via_type']==3 and r['signature'][2:4]==[27575000,23575000])
  if name=='wrong-inner-via-type':core.SetViaType(p.VIATYPE_THROUGH)
  elif name=='undersize-inner-drill':core.SetDrill(75000)
  else:core.SetPosition(access.GetPosition())
 elif name in ['remove-vled-restoration','remove-usb-restoration','orphan-original-usb-branch']:
  ids={'remove-vled-restoration':['1b6a2d3d-836e-5faa-aa27-4be1481b89c5'],'remove-usb-restoration':['74bc4d35-4255-5ef8-9791-f400ed562f0b'],'orphan-original-usb-branch':['327dce02-9f9a-59b0-88d1-2df9b97128ec', 'fa77833a-0c42-517e-8df8-7d519c11cfd8', '50eac968-6b59-51d2-b0ca-d849a29fc23f']}[name]
  for uid in ids:b.Remove(tracks[uid]);held.append(tracks[uid])
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();old=p.LoadBoard(str(policy.PARENT))
  aa,groups,attached=policy.components(b)
  if name=='orphan-original-usb-branch':
   assert '650bb787-5b8c-56cf-88fd-cdd646bb9e56' not in attached,'Original branch fault failed to orphan old copper'
  else:
   ref,pin,expected=('R9','1',42) if name=='remove-vled-restoration' else ('R61','2',33)
   q=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin)
   assert len([o for o in b.GetConnectivity().GetConnectedItems(q) if isinstance(o,p.PAD)])<expected,'Power fault did not split the intended original group'
  try:policy.connectivity(old,b)
  except AssertionError as error:print('REJECTED actual source connectivity loss',name,str(error),flush=True);return
  raise RuntimeError('Actual power/old-Cu loss accepted: '+name)
 elif name in ['move-supply-pad','remove-supply','remove-supply-access','remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead']:
  if name=='move-supply-pad':pads['1'].SetPosition(p.VECTOR2I(1000000,1000000))
  elif name in ['remove-inner-access','remove-second-inner-access','remove-source-access','remove-inner-lead']:
   if name=='remove-inner-access':row=next(r for r in plan['added_copper'] if r['via_type']==3 and r['signature'][2:4]==[27575000,23575000])
   elif name=='remove-source-access':row=next(r for r in plan['added_copper'] if r['via_type']==1 and r['signature'][2:6]==[78225000,13500000,'In1.Cu','In2.Cu'])
   elif name=='remove-second-inner-access':row=next(r for r in plan['added_copper'] if r['via_type']==1 and r['signature'][2:6]==[27250000,23900000,'In3.Cu','In4.Cu'])
   else:row=max((r for r in plan['added_copper'] if r['signature'][0]=='track' and r['signature'][1]=='USB_CC1' and r['signature'][6]=='In3.Cu'),key=lambda r:math.dist(r['signature'][2:4],r['signature'][4:6]))
   o=tracks[row['uuid']];b.Remove(o);held.append(o)
  else:
   o=power if name=='remove-supply' else access if name=='remove-supply-access' else supply;b.Remove(o);held.append(o)
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity()
  def group(q):return frozenset(z.m_Uuid.AsString() for z in b.GetConnectivity().GetConnectedItems(q) if isinstance(z,p.PAD))
  q=pads['1'];otherref,otherpin=('J1','A5');other=next(z for z in b.FindFootprintByReference(otherref).Pads() if z.GetNumber()==otherpin)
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

 assert policy.sha(args.board)==before;policy.audit(args.board)
 (BUILD/'results.json').write_text(json.dumps(rows,indent=2)+'\n');print(str(len(rows)-8)+' fault rejections and eight shared hole controls pass.',flush=True)

if __name__=='__main__':main()
