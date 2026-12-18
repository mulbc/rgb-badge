#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reject complete-cell source faults and prove real native disconnections."""
import argparse,copy,json,re,runpy,shutil,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pcbnew as p
import routing_pair09_front_cell as policy
BUILD=policy.BUILD/'faults'
CASES=['wrong-mpn-r14', 'wrong-mpn-r30', 'wrong-value', 'wrong-net', 'swap-pad-nets', 'move-pair', 'move-r14', 'move-r30', 'wrong-side', 'move-fixed-part', 'local-pad-size', 'wrong-field-id', 'retire-source', 'change-source-copper', 'wrong-original-via-type', 'narrow-added-track', 'wrong-layer-added-track', 'wrong-added-net', 'extra-track', 'extra-via', 'duplicate-track-id', 'duplicate-footprint', 'restore-retired-source', 'wrong-outer-via-type', 'wrong-outer-via-span', 'undersize-outer-pad', 'undersize-outer-drill', 'centre-microvia', 'misalign-selector-stack', 'change-profile', 'change-rules', 'move-supply-pad', 'move-ground-pad', 'remove-row-access', 'remove-selector-access', 'remove-selector-inner', 'remove-gate-lead', 'remove-selector-lead', 'remove-power-access', 'remove-shared-ground-access', 'remove-power-plane']

def trial(source,name):
 plan=policy.load_plan();b=p.LoadBoard(str(source));part=b.FindFootprintByReference('PAIR09');pads={}
 for q in part.Pads():pads.setdefault(q.GetNumber(),q)
 tracks={t.m_Uuid.AsString():t for t in b.GetTracks()};added={r['uuid'] for r in plan['added_copper']};held=[]
 row=lambda net,kind=None:next(r for r in plan['added_copper'] if r['signature'][1]==net and (kind is None or r['signature'][0]==kind))
 leadrow=row('ROW_08_A','track');lead=tracks[leadrow['uuid']];outer=tracks[row('VLED','via')['uuid']]
 selector_outer=next(r for r in plan['added_copper'] if r['signature'][0]=='via' and r['signature'][1]=='ROW_SEL_08' and r['signature'][4:6]==['F.Cu','In1.Cu'])
 selector_inner=next(r for r in plan['added_copper'] if r['signature'][0]=='via' and r['signature'][1]=='ROW_SEL_08' and r['signature'][4:6]==['In1.Cu','In2.Cu'])
 if name.startswith('wrong-mpn-'):next(v for v in b.FindFootprintByReference(name[-3:].upper()).GetFields() if v.GetName()=='MPN').SetText('ERJ2RKF1002X')
 elif name=='wrong-value':part.SetValue('UNAPPROVED_SUBSTITUTION')
 elif name=='wrong-net':pads['1'].SetNetCode(b.FindNet('+3V3_USB').GetNetCode())
 elif name=='swap-pad-nets':
  a,z=pads['1'].GetNetCode(),pads['2'].GetNetCode();pads['1'].SetNetCode(z);pads['2'].SetNetCode(a)
 elif name in ['move-pair','move-r14','move-r30','move-fixed-part']:
  fp=b.FindFootprintByReference({'move-pair':'PAIR09','move-r14':'R14','move-r30':'R30','move-fixed-part':'R18'}[name]);fp.SetPosition(fp.GetPosition()+p.VECTOR2I(25000,0))
 elif name=='wrong-side':part.Flip(part.GetPosition(),p.FLIP_DIRECTION_TOP_BOTTOM)
 elif name=='local-pad-size':pads['1'].SetSize(pads['1'].GetSize()+p.VECTOR2I(25000,0))
 elif name=='wrong-field-id':next(iter(part.GetFields())).SetUuid(p.KIID('00000000-0000-0000-0000-000000000001'))
 elif name=='retire-source':
  t=next(t for uid,t in tracks.items() if uid not in added);b.Remove(t);held.append(t)
 elif name=='change-source-copper':
  t=next(t for uid,t in tracks.items() if uid not in added and not isinstance(t,p.PCB_VIA));t.SetStart(t.GetStart()+p.VECTOR2I(25000,0))
 elif name=='wrong-original-via-type':next(t for uid,t in tracks.items() if uid not in added and isinstance(t,p.PCB_VIA) and t.GetViaType()!=p.VIATYPE_THROUGH).SetViaType(p.VIATYPE_THROUGH)
 elif name=='narrow-added-track':lead.SetWidth(120000)
 elif name=='wrong-layer-added-track':lead.SetLayer(p.F_Cu if lead.GetLayer()!=p.F_Cu else p.B_Cu)
 elif name=='wrong-added-net':pass
 elif name in ['extra-track','duplicate-track-id']:
  t=p.PCB_TRACK(b);t.SetStart(lead.GetStart());t.SetEnd(lead.GetEnd());t.SetLayer(lead.GetLayer());t.SetWidth(200000);t.SetNetCode(lead.GetNetCode())
  if name=='duplicate-track-id':t.SetUuid(p.KIID(lead.m_Uuid.AsString()))
  b.Add(t)
 elif name=='extra-via':
  t=p.PCB_VIA(b);t.SetViaType(p.VIATYPE_MICROVIA);t.SetLayerPair(p.In4_Cu,p.B_Cu);t.SetPosition(p.VECTOR2I(2000000,2000000));t.SetWidth(300000);t.SetDrill(100000);t.SetNetCode(lead.GetNetCode());b.Add(t)
 elif name=='duplicate-footprint':b.Add(p.FOOTPRINT(part))
 elif name=='restore-retired-source':runpy.run_path(str(policy.ROOT/'tools/generate-gauge-supply-routing.py'))['add'](b,plan['retired_copper'][0])
 elif name=='wrong-outer-via-type':outer.SetViaType(p.VIATYPE_BURIED)
 elif name=='wrong-outer-via-span':outer.SetLayerPair(p.In1_Cu,p.In2_Cu)
 elif name=='undersize-outer-pad':outer.SetWidth(250000)
 elif name=='undersize-outer-drill':outer.SetDrill(75000)
 elif name=='centre-microvia':
  t=p.PCB_VIA(b);t.SetViaType(p.VIATYPE_MICROVIA);t.SetLayerPair(p.In2_Cu,p.In3_Cu);t.SetPosition(p.VECTOR2I(2000000,2000000));t.SetWidth(300000);t.SetDrill(100000);t.SetNetCode(lead.GetNetCode());b.Add(t)
 elif name=='misalign-selector-stack':
  t=tracks[selector_inner['uuid']];t.SetPosition(t.GetPosition()+p.VECTOR2I(25000,0))
 elif name in ['change-profile','change-rules']:pass
 elif name in ['move-supply-pad','move-ground-pad','remove-row-access','remove-selector-access','remove-selector-inner','remove-gate-lead','remove-selector-lead','remove-power-access','remove-shared-ground-access','remove-power-plane']:
  targets={'move-supply-pad':('PAIR09','4','R18','1'),'move-ground-pad':('PAIR09','1','C71','2'),'remove-selector-access':('PAIR09','2','U2','18'),'remove-selector-inner':('PAIR09','2','U2','18'),'remove-gate-lead':('R14','2','PAIR09','5'),'remove-selector-lead':('R30','1','U2','18'),'remove-power-access':('PAIR09','4','R18','1'),'remove-shared-ground-access':('PAIR09','1','C71','2'),'remove-power-plane':('PAIR09','4','R18','1')}
  if name=='remove-row-access':
   q=next(q for fp in b.GetFootprints() if fp.GetReference()!='PAIR09' for q in fp.Pads() if q.GetNetname()=='ROW_08_A');target=('PAIR09','3',q.GetParentFootprint().GetReference(),q.GetNumber())
  else:target=targets[name]
  if name.startswith('move-'):pads['4' if name=='move-supply-pad' else '1'].SetPosition(p.VECTOR2I(-5000000,-5000000))
  elif name=='remove-power-plane':
   z=next(z for z in b.Zones() if z.m_Uuid.AsString()=='566adf1a-30fb-5b01-a217-ee87a01be9a9');b.Remove(z);held.append(z)
  else:
   if name=='remove-row-access':uid=row('ROW_08_A','via')['uuid']
   elif name=='remove-selector-access':uid=selector_outer['uuid']
   elif name=='remove-selector-inner':uid=selector_inner['uuid']
   elif name=='remove-gate-lead':uid=next(r['uuid'] for r in plan['added_copper'] if r['signature'][:4]==['track','ROW_GATE_08',83600000,22100000])
   elif name=='remove-selector-lead':uid=next(r['uuid'] for r in plan['added_copper'] if r['signature'][:4]==['track','ROW_SEL_08',83200000,17900000])
   elif name=='remove-shared-ground-access':uid='565fc766-e108-5cf0-99fb-055b4082a30f'
   else:uid=row('VLED','via')['uuid']
   t=tracks[uid];b.Remove(t);held.append(t)
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity()
  def group(ref,pin):
   q=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return frozenset(z.m_Uuid.AsString() for z in b.GetConnectivity().GetConnectedItems(q) if isinstance(z,p.PAD))
  if name=='remove-shared-ground-access':
   own=group('PAIR09','1');all_ground={group(fp.GetReference(),q.GetNumber()) for fp in b.GetFootprints() for q in fp.Pads() if q.GetNetname()=='GND'}
   print('ACTUAL_GROUND_GROUP_SIZES',sorted(map(len,all_ground)),flush=True)
   other=next(((fp.GetReference(),q.GetNumber()) for fp in b.GetFootprints() for q in fp.Pads() if q.GetNetname()=='GND' and group(fp.GetReference(),q.GetNumber())!=own),None)
   assert other is not None,'Shared ground capture fault did not split the original ground group'
   target=('PAIR09','1',*other)
  assert group(*target[:2])!=group(*target[2:]),'Fault failed to physically disconnect terminals'
  try:policy.connectivity(p.LoadBoard(str(policy.PARENT)),b)
  except AssertionError as error:print('REJECTED actual separate native pad groups',name,str(error),flush=True);return
  raise RuntimeError('Actual disconnection accepted: '+name)
 out=BUILD/(name+'.kicad_pcb');p.SaveBoard(str(out),b)
 if name=='wrong-added-net':
  data=out.read_text();i=data.index(leadrow['uuid']);a=data.rfind('\n\t(segment',0,i);z=data.find('\n\t)',i)+4;assert a>=0 and z>i;block=data[a:z];changed=re.sub(r'\(net "[^"]*"\)','(net "+3V3_USB")',block,count=1);assert changed!=block;out.write_text(data[:a]+changed+data[z:])
 for ext in policy.PROFILES:shutil.copyfile(source.with_suffix(ext),out.with_suffix(ext))
 if name=='change-profile':
  profile=json.loads(out.with_suffix('.kicad_pro').read_text());profile['board']['design_settings']['rules']['min_clearance']=.1;out.with_suffix('.kicad_pro').write_text(json.dumps(profile))
 elif name=='change-rules':out.with_suffix('.kicad_dru').write_text(out.with_suffix('.kicad_dru').read_text()+'\n# unreviewed change\n')
 try:policy.audit(out)
 except AssertionError as error:print('REJECTED',name,str(error),flush=True);return
 raise RuntimeError('Fault accepted: '+name)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,required=True);ap.add_argument('--fault',choices=CASES);args=ap.parse_args();BUILD.mkdir(parents=True,exist_ok=True)
 if args.fault:trial(args.board.resolve(),args.fault);return
 before=policy.sha(args.board);policy.audit(args.board);rows=[]
 def run(name):
  r=subprocess.run([sys.executable,__file__,'--board',str(args.board.resolve()),'--fault',name],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);(BUILD/(name+'.log')).write_text(r.stdout);assert r.returncode==0,name+': '+r.stdout;print('Rejected:',name,flush=True);return dict(fault=name,exit_code=0)
 with ThreadPoolExecutor(max_workers=3) as pool:rows.extend(pool.map(run,CASES))
 for name in ['omit-source-contacts','change-conductor-plan']:
  plan=copy.deepcopy(policy.load_plan())
  if name=='omit-source-contacts':plan['original_contacts']={}
  else:plan['added_copper'][0]['signature'][2]+=25000
  try:policy.audit(args.board,plan)
  except AssertionError:rows.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('Plan fault accepted: '+name)
 original=json.loads((policy.BUILD/'current-drc.json').read_text());intrinsic=next(i for i,v in enumerate(original['violations']) if any('of PAIR09 ' in z['description'] for z in v['items']))
 for name in ['shift-intrinsic-position','change-intrinsic-description','change-intrinsic-layer','drop-intrinsic-finding','new-external-finding','ignore-new-check']:
  data=copy.deepcopy(original);v=data['violations'][intrinsic]
  if name=='shift-intrinsic-position':v['items'][0]['pos']['x']+=.025
  elif name=='change-intrinsic-description':v['description']='altered actual clearance'
  elif name=='change-intrinsic-layer':v['items'][0]['description']=v['items'][0]['description'].replace('on F.Cu','on B.Cu')
  elif name=='drop-intrinsic-finding':data['violations'].pop()
  elif name=='new-external-finding':v['items'][1]['uuid']=policy.load_plan()['added_copper'][0]['uuid']
  else:data['ignored_checks'].append({'key':'clearance','description':'not permitted'})
  out=BUILD/(name+'.json');out.write_text(json.dumps(data))
  try:policy.check_drc(out,args.board)
  except AssertionError:rows.append(dict(fault=name,exit_code=0))
  else:raise RuntimeError('DRC fault accepted: '+name)
 rows.extend(runpy.run_path(str(policy.ROOT/'tools/test-row2-routing-guards.py'))['hole_controls']())
 for name in ['front-courtyard-overlap','missing-front-courtyard']:
  b=p.LoadBoard(str(args.board));fp=b.FindFootprintByReference('R14')
  if name=='front-courtyard-overlap':fp.SetPosition(b.FindFootprintByReference('PAIR09').GetPosition())
  else:
   for drawing in fp.GraphicalItems():
    if drawing.GetLayer()==p.F_CrtYd:drawing.SetLayer(p.Dwgs_User)
  try:policy.front_courtyards(b)
  except AssertionError:rows.append(dict(courtyard_control=name,expected='reject',exit_code=0))
  else:raise RuntimeError('Courtyard fault accepted: '+name)
 assert policy.sha(args.board)==before;policy.audit(args.board);(BUILD/'results.json').write_text(json.dumps(rows,indent=2)+'\n');print(str(len(rows))+' fault/hole/courtyard controls pass.',flush=True)
if __name__=='__main__':main()
