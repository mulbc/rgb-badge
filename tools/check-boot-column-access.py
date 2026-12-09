# SPDX-License-Identifier: Apache-2.0
import sys,json,runpy
from pathlib import Path
sys.path.insert(0,'tools');import pcbnew as p,routing_heartbeat as s
f=Path('hardware/coupon/rev-a/build/fixed-routing-9-discovery');path=Path('mechanical/review/boot-column-access-plan.json');assert s.sha(path)=='12c112c90c1e9a3d91b7c16bafd6b18ec353e849563a1231443834e6a7d1bb1f';plan=json.loads(path.read_text());old=p.LoadBoard(str(s.OUTPUT));b=p.LoadBoard(str(s.OUTPUT));aa,original,oc=s.components(old);retired={r['uuid'] for r in plan['retired_copper']};assert retired=={'b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee','c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad'};held=[];h=s.helper()
for t in list(b.GetTracks()):
 if t.m_Uuid.AsString() in retired:
  assert list(h['signature'](b,t))==next(r['signature'] for r in plan['retired_copper'] if r['uuid']==t.m_Uuid.AsString());b.Remove(t);held.append(t)
assert len(held)==2
add=runpy.run_path('tools/generate-gauge-supply-routing.py')['add']
for row in plan['added_copper']:add(b,row)
added={r['uuid'] for r in plan['added_copper']};nt={t.m_Uuid.AsString():t for t in b.GetTracks()};ot={t.m_Uuid.AsString():t for t in old.GetTracks()};assert ot.keys()-nt.keys()==retired and nt.keys()-ot.keys()==added
for uid,t in ot.items():
 if uid in retired:continue
 assert h['signature'](old,t)==h['signature'](b,nt[uid])
 if isinstance(t,p.PCB_VIA):assert t.GetViaType()==nt[uid].GetViaType()
r=dict(source_sha256=s.BOARD_SHA,input_plan_sha256=s.sha(path),retired_copper=plan['retired_copper'],added_copper=plan['added_copper'],selected=False,pcb_written=False,fabrication_release_allowed=False)
try:
 r['full_captures']=runpy.run_path('tools/check-boot-bypass-access.py')['full_captures'](b,added,expected=7);r['holes']=s.hole_audit(b,added);r['geometry_pass']=True
except AssertionError as error:raise AssertionError('Access geometry rejected: '+str(error))
if r['geometry_pass']:
 r['refills']=[]
 for n in range(3):
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();bb,current,attached=s.components(b);lookup={u:(g,cu) for g,(_,cu) in current.items() for u in g};splits=[]
  for g,(uid,cu) in original.items():
   if not g<=lookup[uid][0] or not (cu-retired)<=lookup[uid][1]:splits.append(dict(net=aa[uid].GetNetname(),lost_pads=len(g-lookup[uid][0]),lost_retained_cu=len((cu-retired)-lookup[uid][1])))
  faces=True
  try:s.original_via_faces(b);s.ground_faces(b)
  except AssertionError:faces=False
  rr=dict(native=b.GetConnectivity().GetUnconnectedCount(False),physical=len(current)-188,source_splits=splits,orphan_copper=sorted(set(nt)-attached),original_faces=faces);r['refills'].append(rr);assert rr==dict(native=10,physical=10,source_splits=[dict(net='COL_05_B',lost_pads=1,lost_retained_cu=1)],orphan_copper=[],original_faces=True),rr;mode={q.m_Uuid.AsString() for fp in b.GetFootprints() for q in fp.Pads() if q.GetNetname()=='MODE_BOOT_N'};assert len(mode)==6 and lookup[next(iter(mode))][0]==frozenset(mode);assert len(nt)==20262;print(n,rr,flush=True)
def parts(board):
 return sorted((fp.GetReference(),fp.m_Uuid.AsString(),fp.GetFPIDAsString(),fp.GetValue(),fp.GetLayer(),tuple(fp.GetPosition()),fp.GetOrientationDegrees(),sorted((v.GetName(),v.GetText(),v.m_Uuid.AsString()) for v in fp.GetFields()),sorted((q.GetNumber(),q.m_Uuid.AsString(),q.GetNetname(),tuple(q.GetPosition()),tuple(q.GetSize()),q.GetOrientation().AsDegrees()) for q in fp.Pads())) for fp in board.GetFootprints())
assert parts(old)==parts(b) and len(parts(b))==483
for ext,digest in s.PROFILES.items():assert s.sha(s.OUTPUT.with_suffix(ext))==digest
r.update(status='PASS_PARTIAL_TWO_SIGNAL_ACCESS_ONLY',fixed_parts=483,current_copper_items=20262,retained_original_copper=20243,original_groups=197,boot_physical_pads=6,complete_restoration=False)
f.mkdir(parents=True,exist_ok=True);(f/'boot-column-access-native-audit.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
assert s.sha(s.OUTPUT)==s.BOARD_SHA
