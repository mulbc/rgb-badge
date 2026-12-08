#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Prove heartbeat source/copper/part/drill guards with actual native faults."""
import argparse,copy,json,math,re,runpy,shutil,subprocess,sys
from pathlib import Path
import pcbnew as p
import routing_heartbeat as policy
BUILD=policy.BUILD/'faults'
GENERIC=['wrong-mpn','wrong-value','wrong-net','swap-pad-nets','move-u48','wrong-side','move-fixed-part','local-pad-size','wrong-field-id','retire-source','change-source-copper','wrong-original-via-type','narrow-added-track','wrong-layer-added-track','wrong-added-net','extra-track','extra-via','duplicate-track-id','duplicate-footprint','wrong-access-via-type','wrong-access-via-span','undersize-access-pad','undersize-access-drill','wrong-core-type','undersize-core-drill','move-core-onto-access']
NATIVE=['move-heartbeat-pad','remove-heartbeat-lead','remove-source-access','remove-lower-pair','remove-inner-core','remove-f-access','remove-in1-access','remove-target-access','widen-neck-clearance']
GENERIC+=['undersize-neck','extend-neck','bend-neck']
CASES=GENERIC+NATIVE

def trial(source,name):
 plan=policy.load_plan();b=p.LoadBoard(str(source));part=b.FindFootprintByReference('U48');pads={q.GetNumber():q for q in part.Pads()};tracks={t.m_Uuid.AsString():t for t in b.GetTracks()};added={r['uuid'] for r in plan['added_copper']};held=[]
 leaduid=next(r['added_uuid'] for r in plan['original_contacts'] if r['pad']==['U48','2']);lead=tracks[leaduid]
 def via(xy,span):return next(tracks[r['uuid']] for r in plan['added_copper'] if r['signature'][0]=='via' and r['signature'][2:6]==[*xy,*span])
 access=via([110000000,27250000],['In4.Cu','B.Cu']);core=via([109650000,26900000],['In2.Cu','In3.Cu']);ordinary=next(tracks[r['uuid']] for r in plan['added_copper'] if r['via_type'] is None and r['signature'][7]==200000)
 def remove(o):b.Remove(o);held.append(o)
 if name=='wrong-mpn':next(v for v in b.FindFootprintByReference('R6').GetFields() if v.GetName()=='MPN').SetText('ERJ2RKF1002X')
 elif name=='wrong-value':part.SetValue('2k 1%')
 elif name=='wrong-net':pads['1'].SetNetCode(b.FindNet('GND').GetNetCode())
 elif name=='swap-pad-nets':
  a,z=pads['1'].GetNetCode(),pads['2'].GetNetCode();pads['1'].SetNetCode(z);pads['2'].SetNetCode(a)
 elif name=='move-u48':part.SetPosition(part.GetPosition()+p.VECTOR2I(25000,0))
 elif name=='wrong-side':part.Flip(part.GetPosition(),p.FLIP_DIRECTION_TOP_BOTTOM)
 elif name=='move-fixed-part':
  fp=b.FindFootprintByReference('R18');fp.SetPosition(fp.GetPosition()+p.VECTOR2I(25000,0))
 elif name=='local-pad-size':pads['1'].SetSize(pads['1'].GetSize()+p.VECTOR2I(25000,0))
 elif name=='wrong-field-id':next(iter(part.GetFields())).SetUuid(p.KIID('00000000-0000-0000-0000-000000000001'))
 elif name=='retire-source':remove(next(t for uid,t in tracks.items() if uid not in added))
 elif name=='change-source-copper':
  t=next(t for uid,t in tracks.items() if uid not in added and not isinstance(t,p.PCB_VIA));t.SetStart(t.GetStart()+p.VECTOR2I(25000,0))
 elif name=='wrong-original-via-type':next(t for uid,t in tracks.items() if uid not in added and isinstance(t,p.PCB_VIA) and t.GetViaType()!=p.VIATYPE_THROUGH).SetViaType(p.VIATYPE_THROUGH)
 elif name=='narrow-added-track':ordinary.SetWidth(120000)
 elif name=='undersize-neck':lead.SetWidth(100000)
 elif name=='extend-neck':lead.SetEnd(lead.GetEnd()+p.VECTOR2I(0,-25000))
 elif name=='bend-neck':lead.SetEnd(lead.GetEnd()+p.VECTOR2I(25000,0))
 elif name=='wrong-layer-added-track':lead.SetLayer(p.F_Cu)
 elif name=='wrong-added-net':pass
 elif name in ['extra-track','duplicate-track-id']:
  t=p.PCB_TRACK(b);t.SetStart(lead.GetStart() if name=='duplicate-track-id' else p.VECTOR2I(1000000,1000000));t.SetEnd(lead.GetEnd() if name=='duplicate-track-id' else p.VECTOR2I(2000000,1000000));t.SetLayer(p.B_Cu);t.SetWidth(200000);t.SetNetCode(lead.GetNetCode())
  if name=='duplicate-track-id':t.SetUuid(p.KIID(lead.m_Uuid.AsString()))
  b.Add(t)
 elif name=='extra-via':
  t=p.PCB_VIA(b);t.SetPosition(p.VECTOR2I(2000000,2000000));t.SetViaType(p.VIATYPE_MICROVIA);t.SetLayerPair(p.In4_Cu,p.B_Cu);t.SetWidth(300000);t.SetDrill(100000);t.SetNetCode(lead.GetNetCode());b.Add(t)
 elif name=='duplicate-footprint':
  t=p.FOOTPRINT(part);b.Add(t);held.append(t)
 elif name=='wrong-access-via-type':access.SetViaType(p.VIATYPE_BURIED)
 elif name=='wrong-access-via-span':access.SetLayerPair(p.In1_Cu,p.In2_Cu)
 elif name=='undersize-access-pad':access.SetWidth(250000)
 elif name=='undersize-access-drill':access.SetDrill(75000)
 elif name=='wrong-core-type':core.SetViaType(p.VIATYPE_THROUGH)
 elif name=='undersize-core-drill':core.SetDrill(75000)
 elif name=='move-core-onto-access':core.SetPosition(access.GetPosition())
 elif name in NATIVE:
  if name=='widen-neck-clearance':
   lead.SetWidth(200000)
   try:policy.new_copper_clearance(b,plan)
   except AssertionError:print('REJECTED actual full-width neck foreign clearance',flush=True);return
   raise RuntimeError('Widened neck did not violate actual clearance')
  if name=='move-heartbeat-pad':next(q for q in part.Pads() if q.GetNumber()=='2').SetPosition(p.VECTOR2I(1000000,1000000))
  elif name=='remove-heartbeat-lead':remove(lead)
  elif name=='remove-source-access':remove(access)
  elif name=='remove-lower-pair':remove(via([110000000,27250000],['In3.Cu','In4.Cu']))
  elif name=='remove-inner-core':remove(core)
  elif name=='remove-f-access':remove(via([109300000,26550000],['F.Cu','In1.Cu']))
  elif name=='remove-in1-access':remove(via([109300000,26550000],['In1.Cu','In2.Cu']))
  elif name=='remove-target-access':remove(via([32350000,17400000],['In4.Cu','B.Cu']))
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity()
  def group(ref,pin):
   q=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return frozenset(v.m_Uuid.AsString() for v in b.GetConnectivity().GetConnectedItems(q) if isinstance(v,p.PAD))
  assert group('U48','2')!=group('R103','1'),'Fault did not disconnect heartbeat terminals: '+name
  try:policy.connectivity(p.LoadBoard(str(policy.PARENT)),b)
  except AssertionError:print('REJECTED actual native disconnection:',name,flush=True);return
  raise RuntimeError('Actual native fault accepted: '+name)
 out=BUILD/(name+'.kicad_pcb');p.SaveBoard(str(out),b)
 if name=='wrong-added-net':
  text=out.read_text();i=text.index(leaduid);a=text.rfind('\n\t(segment',0,i);z=text.find('\n\t)',i)+4;assert a>=0 and z>i;block=text[a:z];changed=re.sub(r'\(net "[^"]*"\)','(net "GND")',block,count=1);assert changed!=block;out.write_text(text[:a]+changed+text[z:])
 for ext in policy.PROFILES:shutil.copyfile(source.with_suffix(ext),out.with_suffix(ext))
 try:policy.audit(out)
 except AssertionError as error:print('REJECTED',name,str(error),flush=True);return
 raise RuntimeError('Fault accepted: '+name)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,required=True);ap.add_argument('--fault',choices=CASES);args=ap.parse_args();BUILD.mkdir(parents=True,exist_ok=True)
 if args.fault:trial(args.board.resolve(),args.fault);return
 before=policy.sha(args.board);policy.audit(args.board);results=[]
 for name in CASES:
  r=subprocess.run([sys.executable,__file__,'--board',str(args.board.resolve()),'--fault',name],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);(BUILD/(name+'.log')).write_text(r.stdout);assert r.returncode==0,r.stdout;results.append(dict(fault=name,exit_code=0));print('Rejected:',name,flush=True)
 for name in ['omit-source-contacts','change-conductor-plan']:
  plan=copy.deepcopy(policy.load_plan())
  if name=='omit-source-contacts':plan['original_contacts']=[]
  else:plan['added_copper'][0]['signature'][2]+=25000
  try:policy.audit(args.board,plan)
  except AssertionError:results.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('Plan fault accepted: '+name)
 original=json.loads((policy.BUILD/'current-drc.json').read_text())
 for name in ['shift-intrinsic-position','change-intrinsic-description','drop-intrinsic-finding','ignore-new-check']:
  data=copy.deepcopy(original)
  if name=='shift-intrinsic-position':data['violations'][0]['items'][0]['pos']['x']+=.025
  elif name=='change-intrinsic-description':data['violations'][0]['description']='altered actual clearance'
  elif name=='drop-intrinsic-finding':data['violations'].pop()
  else:data['ignored_checks'].append({'key':'clearance','description':'not permitted'})
  out=BUILD/(name+'.json');out.write_text(json.dumps(data))
  try:policy.check_drc(out,args.board)
  except AssertionError:results.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('DRC fault accepted: '+name)
 results.extend(runpy.run_path(str(policy.ROOT/'tools/test-row2-routing-guards.py'))['hole_controls']())
 base=runpy.run_path(str(policy.ROOT/'tools/test-vbus-sense-guards.py'));base['microvia_hole_control'].__globals__['policy']=policy;results.append(base['microvia_hole_control'](args.board))
 for ref,pin in [('R78','2'),('PROJ_U1_3','54')]:
  b=p.LoadBoard(str(args.board));added={r['uuid'] for r in policy.load_plan()['added_copper']};target=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);v=next(t for t in b.GetTracks() if t.m_Uuid.AsString() in added and isinstance(t,p.PCB_VIA) and t.GetNetname()=='DISPLAY_HEARTBEAT' and t.IsOnLayer(p.B_Cu));v.SetPosition(target.GetPosition())
  try:policy.full_capture_clearance(b,added)
  except AssertionError as error:assert str(error).startswith('Full designed capture clearance:');results.append(dict(fault='full-annulus-onto-'+ref+'-'+pin,exit_code=0))
  else:raise RuntimeError('Full capture collision accepted')
 assert policy.sha(args.board)==before;policy.audit(args.board);(BUILD/'results.json').write_text(json.dumps(results,indent=2)+'\n');print('PASS',len(results),'fault/drill controls',flush=True)
if __name__=='__main__':main()
