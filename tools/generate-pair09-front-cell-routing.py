#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the frozen complete front ROW08 cell; no fabrication output."""
import argparse
from pathlib import Path
import runpy
import shutil
import pcbnew as p
import routing_pair09_front_cell as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args();out=args.output.resolve()
 assert out==policy.OUTPUT or (policy.ROOT/'hardware/coupon/rev-a/build').resolve() in out.parents
 assert out.suffix=='.kicad_pcb' and out!=policy.PARENT
 plan=policy.load_plan();old=p.LoadBoard(str(policy.PARENT));b=p.LoadBoard(str(policy.PARENT));h=policy.helper();held=[]
 retired={r['uuid']:r for r in plan['retired_copper']}
 for t in list(b.GetTracks()):
  uid=t.m_Uuid.AsString()
  if uid not in retired:continue
  row=retired[uid];assert list(h['signature'](b,t))==row['signature'] and (int(t.GetViaType()) if isinstance(t,p.PCB_VIA) else None)==row['via_type']
  b.Remove(t);held.append(t)
 assert len(held)==271
 for ref,pose in plan['poses'].items():
  fp=b.FindFootprintByReference(ref);assert fp.GetLayer()==p.B_Cu
  fp.Flip(fp.GetPosition(),p.FLIP_DIRECTION_LEFT_RIGHT);fp.SetOrientationDegrees(pose['orientation_degrees']);fp.SetPosition(p.VECTOR2I(*pose['position_iu']))
 add=runpy.run_path(str(policy.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
 for row in plan['added_copper']:add(b,row)
 out.parent.mkdir(parents=True,exist_ok=True)
 for ext in policy.PROFILES:shutil.copyfile(policy.PARENT.with_suffix(ext),out.with_suffix(ext))
 sort=runpy.run_path(str(policy.ROOT/'tools/generate-paired-charger-114mm-routing.py'))['sorted_native_tracks'];hashes=[]
 for i in range(3):
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();policy.connectivity(old,b,plan)
  p.SaveBoard(str(out),b);out.write_text(sort(out.read_text(),expected=len(list(b.GetTracks()))));hashes.append(policy.sha(out));print('PAIR09_FRONT_CELL_REPLAY_FILL',i+1,hashes[-1],flush=True)
 assert hashes==[policy.BOARD_SHA]*3,'Replay differs from the frozen prototype'
 # Native SaveBoard expands project UI metadata; restore the frozen profile
 # after the final save, as in the preceding qualified generators.
 for ext in policy.PROFILES:shutil.copyfile(policy.PARENT.with_suffix(ext),out.with_suffix(ext))
 result=policy.audit(out);print(dict(sha256=hashes[-1],stable_refills=3,**result),flush=True)

if __name__=='__main__':main()
