#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reconstruct and inspect actual source-attached endpoint access in RAM only."""
import json,runpy
from collections import defaultdict,Counter
import pcbnew as p
import routing_heartbeat as source
from routing_gauge_supply import contacts
PLAN=source.ROOT/'mechanical/review/clear-front-access-plan.json'
DIGEST='4dc8c81c5965db1ec73a8ad1dd52f14d19f089d6b966077b17efc2d12ebfe77e'

def full_captures(board,added):
 objects=list(board.GetTracks())+[q for fp in board.GetFootprints() for q in fp.Pads()];layers=list(board.GetEnabledLayers().CuStack());bins=defaultdict(dict)
 def cells(box):return [(x,y) for x in range(box.GetX()//1000000,box.GetRight()//1000000+1) for y in range(box.GetY()//1000000,box.GetBottom()//1000000+1)]
 for o in objects:
  box=o.GetBoundingBox();box.Inflate(200000)
  for l in layers:
   if o.IsOnLayer(l):
    for cell in cells(box):bins[(l,*cell)][o.m_Uuid.AsString()]=o
 checked=0
 for o in objects:
  if o.m_Uuid.AsString() not in added:continue
  if isinstance(o,p.PCB_VIA):checked+=1
  for l in layers:
   if not o.IsOnLayer(l):continue
   shape=p.SHAPE_CIRCLE(o.GetPosition(),o.GetWidth(l)//2) if isinstance(o,p.PCB_VIA) else o.GetEffectiveShape(l)
   for z in {u:z for c in cells(o.GetBoundingBox()) for u,z in bins[(l,*c)].items()}.values():
    if z.GetNetCode()==o.GetNetCode():continue
    other=p.SHAPE_CIRCLE(z.GetPosition(),z.GetWidth(l)//2) if isinstance(z,p.PCB_VIA) else z.GetEffectiveShape(l)
    assert not p.SHAPE.Collide(shape,other,199990),'Full designed access capture/Cu conflict'
 assert checked==16
 return checked

def main():
 assert source.sha(PLAN)==DIGEST and source.sha(source.OUTPUT)==source.BOARD_SHA
 plan=json.loads(PLAN.read_text());assert plan['selected'] is plan['complete_signal_join'] is plan['fabrication_release_allowed'] is False
 contract=json.loads((source.ROOT/'mechanical/review/coupon-canonical-net-contract.json').read_text())['components']
 for ref,pin in [plan['source_port'],plan['target_port']]:assert contract[ref]['pins'][pin]['native_net']=='DISPLAY_CLEAR_OK'
 old=p.LoadBoard(str(source.OUTPUT));board=p.LoadBoard(str(source.OUTPUT));aa,original,oc=source.components(old);assert len(original)==197 and len(oc)==20245
 add=runpy.run_path(str(source.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
 for row in plan['added_copper']:add(board,row)
 added={r['uuid'] for r in plan['added_copper']};nt={t.m_Uuid.AsString():t for t in board.GetTracks()};ot={t.m_Uuid.AsString():t for t in old.GetTracks()};h=source.helper()
 assert nt.keys()-ot.keys()==added and len(added)==32
 for uid,t in ot.items():
  assert h['signature'](old,t)==h['signature'](board,nt[uid])
  if isinstance(t,p.PCB_VIA):assert t.GetViaType()==nt[uid].GetViaType()
 for row in plan['added_copper']:
  t=nt[row['uuid']];assert list(h['signature'](board,t))==row['signature']
  if isinstance(t,p.PCB_VIA):assert int(t.GetViaType())==row['via_type']
  else:assert t.GetWidth()==200000
 assert len(list(old.GetFootprints()))==len(list(board.GetFootprints()))==483
 def parts(b):
  return sorted((fp.GetReference(),fp.m_Uuid.AsString(),fp.GetFPIDAsString(),fp.GetValue(),fp.GetLayer(),tuple(fp.GetPosition()),fp.GetOrientationDegrees(),sorted((v.GetName(),v.GetText(),v.m_Uuid.AsString()) for v in fp.GetFields()),sorted((q.GetNumber(),q.m_Uuid.AsString(),q.GetNetname(),tuple(q.GetPosition()),tuple(q.GetSize()),q.GetOrientation().AsDegrees()) for q in fp.Pads())) for fp in b.GetFootprints())
 assert parts(old)==parts(board),'Fixed part/pad/field geometry changed'

 full=full_captures(board,added);holes=source.hole_audit(board,added);refills=[]
 for _ in range(3):
  p.ZONE_FILLER(board).Fill(board.Zones());board.BuildConnectivity();bb,current,attached=source.components(board);lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g}
  for g,(uid,cu) in original.items():assert g<=lookup[uid][0] and cu<=lookup[uid][1],('Original group/Cu lost',aa[uid].GetNetname())
  assert len(attached)==len(list(board.GetTracks()))==20277 and len(current)==197 and board.GetConnectivity().GetUnconnectedCount(False)==9
  source.original_via_faces(board);source.ground_faces(board);refills.append(dict(native_opens=9,physical_opens=9,prior_groups_preserved=197,retained_original_copper=20245,orphan_copper=0))
 finite=contacts(old,board,added);groups=[]
 for row in finite:
  uid=row['source_uuid'];matches=[g for g,(_,cu) in original.items() if uid in g or uid in cu];assert len(matches)==1;g=matches[0];names=sorted([aa[u].GetParentFootprint().GetReference(),aa[u].GetNumber()] for u in g);groups.append(dict(row,source_group_pads=names))
 assert any(r['pad']==plan['source_port'] for r in finite)
 assert any(plan['target_port'] in r['source_group_pads'] for r in groups),'No real old target-group contact'
 for ext,digest in source.PROFILES.items():assert source.sha(source.OUTPUT.with_suffix(ext))==digest
 assert source.sha(source.OUTPUT)==source.BOARD_SHA
 folder=source.ROOT/'hardware/coupon/rev-a/build/fixed-routing-9-discovery';folder.mkdir(parents=True,exist_ok=True);out=dict(status='PASS_PARTIAL_RAM_ACCESS_ONLY',fixed_parts=483,source_profiles_unchanged=True,source_copper_ledger_unchanged=True,plan_sha256=DIGEST,source_sha256=source.BOARD_SHA,refills=refills,full_designed_captures=full,hole_audit=holes,original_contacts=groups,selected=False,complete_signal_join=False,pcb_written=False,fabrication_release_allowed=False);(folder/'clear-front-access-native-audit.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS partial native access:197 original groups/20245 Cu/483 fixed parts,three9-open fills,full16 captures/holes/faces and real original contacts; no join or selected PCB',flush=True)
if __name__=='__main__':main()
