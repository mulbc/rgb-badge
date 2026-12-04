#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Native complete-cell gate and byte-exact original-source reconstruction."""
import argparse
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import pcbnew as p
import routing_pair04_front_cell as policy

CLI='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'

def drc(board,out):
 result=subprocess.run([CLI,'pcb','drc','--format','json','--output',str(out),str(board)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 out.with_suffix('.log').write_text(result.stdout);assert result.returncode==0,result.stdout

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();policy.BUILD.mkdir(parents=True,exist_ok=True)
 table='(fp_lib_table (lib (name "rgb-badge-coupon")(type "KiCad")(uri "'+str(policy.ROOT/'hardware/coupon/rev-a/footprints/rgb-badge-coupon.pretty')+'")(options "")(descr "Local source")))\n'
 (policy.BUILD/'fp-lib-table').write_text(table)
 if (policy.ROOT/'hardware/coupon/rev-a/build').resolve() in board.parents:(board.parent/'fp-lib-table').write_text(table)
 before=policy.sha(board);assert before==policy.BOARD_SHA
 result=policy.audit(board);report=policy.BUILD/'current-drc.json';drc(board,report);policy.check_drc(report,board)
 assert len(json.loads(report.read_text())['unconnected_items'])==15
 print('COMPLETE_CELL_FORWARD_AND_EXACT104_PASS',flush=True)
 plan=policy.load_plan();b=p.LoadBoard(str(board));old=p.LoadBoard(str(policy.PARENT));added={r['uuid'] for r in plan['added_copper']};held=[]
 for t in list(b.GetTracks()):
  if t.m_Uuid.AsString() in added:b.Remove(t);held.append(t)
 assert len(held)==78
 add=runpy.run_path(str(policy.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
 for row in plan['retired_copper']:add(b,row)
 for ref in plan['poses']:
  a=old.FindFootprintByReference(ref);z=b.FindFootprintByReference(ref);replacement=p.FOOTPRINT(a);fields={v.GetName():v for v in a.GetFields()}
  for v in replacement.GetFields():v.SetUuid(fields[v.GetName()].m_Uuid)
  b.Remove(z);held.append(z);b.Add(replacement)
 out=policy.BUILD/'original-restored.kicad_pcb';sort=runpy.run_path(str(policy.ROOT/'tools/generate-paired-charger-114mm-routing.py'))['sorted_native_tracks'];hashes=[]
 ot={t.m_Uuid.AsString():t for t in old.GetTracks()};nt={t.m_Uuid.AsString():t for t in b.GetTracks()};assert ot.keys()==nt.keys() and len(nt)==19155;h=policy.helper()
 for uid,t in ot.items():
  assert h['signature'](old,t)==h['signature'](b,nt[uid])
  if isinstance(t,p.PCB_VIA):assert t.GetViaType()==nt[uid].GetViaType()
 for ext in policy.PROFILES:shutil.copyfile(policy.PARENT.with_suffix(ext),out.with_suffix(ext))
 p.SaveBoard(str(out),b);out.write_text(sort(out.read_text(),expected=len(nt)));b=p.LoadBoard(str(out));original_groups=set(policy.components(old)[1])
 assert len(original_groups)==204
 for i in range(3):
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();assert b.GetConnectivity().GetUnconnectedCount(False)==16 and set(policy.components(b)[1])==original_groups
  p.SaveBoard(str(out),b);out.write_text(sort(out.read_text(),expected=len(list(b.GetTracks()))));hashes.append(policy.sha(out));print('PAIR04_FRONT_CELL_INVERSE_FILL',i+1,hashes[-1],flush=True)
 assert hashes==[policy.PARENT_SHA]*3,'Inverse is not byte-identical to the original source'
 for ext in policy.PROFILES:shutil.copyfile(policy.PARENT.with_suffix(ext),out.with_suffix(ext))
 other={z.m_Uuid.AsString():z for z in b.Zones()};xor=[]
 for z in old.Zones():
  layer=z.GetLayer();delta=p.SHAPE_POLY_SET(z.GetFilledPolysList(layer));delta.BooleanXor(other[z.m_Uuid.AsString()].GetFilledPolysList(layer));assert delta.OutlineCount()==0,'Inverse filled geometry differs';xor.append(z.m_Uuid.AsString())
 assert len(xor)==9
 rr=policy.BUILD/'original-restored-drc.json';drc(out,rr);policy.previous.check_drc(rr,out)
 assert policy.sha(board)==before and policy.sha(policy.PARENT)==policy.PARENT_SHA
 result.update({'SPDX-License-Identifier':'CERN-OHL-S-2.0','status':'PASS_CAD_CONTINUITY_ONLY','source_sha256':policy.PARENT_SHA,'board_sha256':before,'plan_sha256':policy.PLAN_SHA,'intrinsic_findings':104,'drc_sha256':policy.sha(report),'inverse_hashes':hashes,'inverse_parent_bytes_equal':True,'inverse_exact_integer_fill_xor_empty':xor,'inverse_all204_groups_equal':True,'inverse_exact104':True,'fabrication_release_allowed':False})
 (policy.BUILD/'current-audit.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(result,flush=True)

if __name__=='__main__':main()
