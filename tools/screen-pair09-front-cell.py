#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay exact front-cell placement and original private-contact catalogues."""
import json,runpy
import pcbnew as p
import routing_r12_gate as source
from routing_pair01_supply import contact_catalog
load_plan=runpy.run_path(str(source.ROOT/'tools/check-next-routing-discovery.py'))['load_plan']

def main():
 plan=load_plan();b=p.LoadBoard(str(source.OUTPUT));before=source.sha(source.OUTPUT);h=source.helper();pads,groups,attached=source.components(b)
 assert len(groups)==206 and len(attached)==19476 and b.GetConnectivity().GetUnconnectedCount(False)==18
 retired=plan['bottom_pair09']['retired_copper'];tracks={t.m_Uuid.AsString():t for t in b.GetTracks()}
 for row in retired:
  t=tracks[row['uuid']];assert list(h['signature'](b,t))==row['signature'] and (int(t.GetViaType()) if isinstance(t,p.PCB_VIA) else None)==row['via_type']
 assert contact_catalog(b,{r['uuid'] for r in retired})==plan['bottom_pair09']['original_contacts']
 poses=plan['front_cell']['poses'];identities={f.GetReference():(list(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer()) for f in b.GetFootprints()}
 for row in plan['front_cell']['source_parts']:
  fp=b.FindFootprintByReference(row['ref']);assert fp.GetValue()==row['value'] and {v.GetName():v.GetText() for v in fp.GetFields()}==row['fields'] and list(fp.GetPosition())==row['position'] and fp.GetOrientationDegrees()==row['angle']
  assert [dict(pin=q.GetNumber(),net=q.GetNetname()) for q in fp.Pads()]==row['pins']
  if row['ref']=='R14':assert fp.GetField('MPN').GetText()=='ERJ2RKF1001X'
  if row['ref']=='R30':assert fp.GetField('MPN').GetText()=='ERJ2RKF1003X'
  assert fp.GetLayer()==p.B_Cu;pose=poses[row['ref']];fp.Flip(fp.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);fp.SetOrientationDegrees(pose['orientation_degrees']);fp.SetPosition(p.VECTOR2I(*pose['position_iu']))
 for fp in b.GetFootprints():
  if fp.GetReference() not in poses:assert identities[fp.GetReference()]==(list(fp.GetPosition()),fp.GetOrientationDegrees(),fp.GetLayer())
 geometry=runpy.run_path(str(source.ROOT/'tools/screen-converter-inductor-locality.py'))['geometry']
 def court(fp):
  fp.BuildCourtyardCaches();z=fp.GetCourtyard(p.F_CrtYd);assert z.OutlineCount()==1 and z.HoleCount(0)==0;c=z.COutline(0);a=[tuple(c.CPoint(i)) for i in range(c.PointCount())];assert geometry.convex(a);return a
 front={fp.GetReference():court(fp) for fp in b.GetFootprints() if fp.GetLayer()==p.F_Cu};collisions=[]
 for ref in poses:
  for other,z in front.items():
   if other!=ref and geometry.intersects(front[ref],z):collisions.append([ref,other])
 assert collisions==plan['front_cell']['expected_courtyard_collisions']==[]
 clearance=source.previous.previous.new_copper_clearance(b,dict(poses=poses,added_copper=[]))
 assert len(list(b.GetTracks()))==19476 and before==source.sha(source.OUTPUT)
 out=source.ROOT/'hardware/coupon/rev-a/build/pair09-cell-discovery';out.mkdir(parents=True,exist_ok=True)
 result=dict(source_sha256=before,source_groups=206,source_copper=19476,all480_other_poses_fixed=True,exact_original13_contacts=True,front_parts_checked=len(front),courtyard_collisions=[],moved_pad_clearance=clearance,poses=poses,selected=False,pcb_written=False,routing_allowed=False,fabrication_release_allowed=False)
 (out/'public-front-check.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
if __name__=='__main__':main()
