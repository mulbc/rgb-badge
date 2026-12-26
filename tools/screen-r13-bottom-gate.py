# SPDX-License-Identifier: Apache-2.0
#!/usr/bin/env python3
"""Replay ADR0313's bounded native R13 screen; no PCB write."""
import pcbnew as p,sys,json,math,runpy
from pathlib import Path
from collections import defaultdict,Counter
sys.path.insert(0,'tools');import routing_r12_gate as policy
f=Path('hardware/coupon/rev-a/build/r13-gate-discovery');f.mkdir(parents=True,exist_ok=True);b=p.LoadBoard(str(policy.OUTPUT));assert policy.sha(policy.OUTPUT)==policy.BOARD_SHA;sig=policy.helper()['signature'];original=b.FindFootprintByReference('R13');assert next(v.GetText() for v in original.GetFields() if v.GetName()=='MPN')=='ERJ2RKF1001X';assert original.GetLayer()==p.B_Cu
port=next(q for q in b.FindFootprintByReference('PAIR08').Pads() if q.GetNumber()=='4');gates=[q for q in b.FindFootprintByReference('PAIR08').Pads() if q.GetNumber() in ['5','6']];assert len(gates)==3
main={o.m_Uuid.AsString() for o in b.GetConnectivity().GetConnectedItems(port) if isinstance(o,p.PAD)};assert len(main)==41;assert all(q.IsOnLayer(p.B_Cu) for q in [port]+gates)
gategrp={o.m_Uuid.AsString() for o in b.GetConnectivity().GetConnectedItems(gates[0]) if isinstance(o,p.PAD)};assert gategrp=={q.m_Uuid.AsString() for q in gates}
layers=list(b.GetEnabledLayers().CuStack());bins=defaultdict(dict)
def cells(box):return [(x,y) for x in range(box.GetX()//1000000,box.GetRight()//1000000+1) for y in range(box.GetY()//1000000,box.GetBottom()//1000000+1)]
for o in list(b.GetTracks())+[q for fp in b.GetFootprints() if fp.GetReference()!='R13' for q in fp.Pads()]:
 if not o.IsOnLayer(p.B_Cu):continue
 box=o.GetBoundingBox();box.Inflate(200000)
 for c in cells(box):bins[c][o.m_Uuid.AsString()]=o

def clear(o,extra=()):
 obs={u:z for c in cells(o.GetBoundingBox()) for u,z in bins[c].items()}
 return all(o.GetNetCode()==z.GetNetCode() or not z.IsOnLayer(p.B_Cu) or not o.GetEffectiveShape(p.B_Cu).Collide(z.GetEffectiveShape(p.B_Cu),199990) for z in list(obs.values())+list(extra))
g=runpy.run_path('tools/screen-converter-inductor-locality.py');courts=[(fp.GetReference(),poly) for fp in b.GetFootprints() if fp.GetReference()!='R13' and fp.GetLayer()==p.B_Cu for poly in g['courtyards'](fp)];assert len(courts)==220

def wire(a,z,net):
 o=p.PCB_TRACK(b);o.SetStart(p.VECTOR2I(*a));o.SetEnd(p.VECTOR2I(*z));o.SetLayer(p.B_Cu);o.SetWidth(200000);o.SetNetCode(net);return o
counts=Counter();found=[];tested=0;held=[]
for angle in [0,90,180,270]:
 fp=p.FOOTPRINT(original);held.append(fp);fp.SetOrientationDegrees(angle)
 for x in range(76500000,79000001,50000):
  for y in range(13500000,19500001,50000):
   tested+=1;fp.SetPosition(p.VECTOR2I(x,y));own=g['courtyards'](fp)
   if any(g['geometry'].intersects(a,z) for a in own for _,z in courts):counts['courtyard']+=1;continue
   pads={q.GetNumber():q for q in fp.Pads()}
   if not all(clear(q) for q in pads.values()):counts['pad_copper']+=1;continue
   a=tuple(pads['1'].GetPosition());z=tuple(port.GetPosition());powerpaths=[[a,z],[a,(a[0],z[1]),z],[a,(z[0],a[1]),z]];options=[]
   for powerpts in powerpaths:
    pp=[wire(a,z,pads['1'].GetNetCode()) for a,z in zip(powerpts,powerpts[1:]) if a!=z];pl=sum(o.GetLength() for o in pp)/1e6
    if pl>6 or not all(clear(o,pads.values()) for o in pp):continue
    for q in gates:
     a=tuple(pads['2'].GetPosition());z=tuple(q.GetPosition());gatepaths=[[a,z],[a,(a[0],z[1]),z],[a,(z[0],a[1]),z]]
     for gatepts in gatepaths:
      gg=[wire(a,z,pads['2'].GetNetCode()) for a,z in zip(gatepts,gatepts[1:]) if a!=z];gl=sum(o.GetLength() for o in gg)/1e6
      if gl<=12 and all(clear(o,list(pads.values())+pp) for o in gg):options.append((pl+gl,pl,gl,q.m_Uuid.AsString(),pp+gg))
   if not options:counts['lead_copper']+=1;continue
   _,pl,gl,uid,ww=min(options,key=lambda v:v[:4]);counts['complete']+=1;found.append(dict(position_iu=[x,y],orientation_degrees=angle,layer='B.Cu',power_length_mm=pl,gate_length_mm=gl,gate_source_pad_uuid=uid,new_copper=[dict(signature=list(sig(b,o)),via_type=None) for o in ww]))
 print('POSES',tested,dict(counts),flush=True)
found.sort(key=lambda r:(r['power_length_mm']+r['gate_length_mm'],r['position_iu'],r['orientation_degrees']));result=dict(source_sha256=policy.BOARD_SHA,tested_poses=tested,counts=counts,complete_pose_count=len(found),best=found[:24],supply_source_pad_uuid=port.m_Uuid.AsString(),main_supply_pads=sorted(main),source_gate_pad_uuids=sorted(gategrp),read_only=True,selected=False,retired_copper=[],fabrication_release_allowed=False);(f/'screen.json').write_text(json.dumps(result,indent=2)+'\n');print('RESULT',tested,dict(counts),len(found),found[:1],flush=True)
