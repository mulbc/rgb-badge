#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Rebuild the rejected equal-count topology in RAM; never write its PCB."""
import json,runpy
from pathlib import Path
import pcbnew as p
import routing_usb_cc1 as source
load=runpy.run_path(str(source.ROOT/'tools/check-column-latch-partial-plan.py'))['load_plan']
def main():
 d=load();before=source.sha(source.OUTPUT);old=p.LoadBoard(str(source.OUTPUT));b=p.LoadBoard(str(source.OUTPUT));retired={r['uuid'] for r in d['retired_copper']};held=[]
 for t in list(b.GetTracks()):
  if t.m_Uuid.AsString() in retired:assert list(source.helper()['signature'](b,t))==d['retired_copper'][0]['signature'];b.Remove(t);held.append(t)
 assert len(held)==1
 add=runpy.run_path(str(source.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
 for row in d['added_copper']:add(b,row)
 added={r['uuid'] for r in d['added_copper']};source.new_copper_clearance(b,d);holes=source.hole_audit(b,added);aa,original,oa=source.components(old);proof=[]
 for _ in range(3):
  p.ZONE_FILLER(b).Fill(b.Zones());b.BuildConnectivity();bb,current,attached=source.components(b);lookup={u:(g,items) for g,(_,items) in current.items() for u in g};splits=[]
  for g,(uid,items) in original.items():
   if not g<=lookup[uid][0]:splits.append(dict(net=aa[uid].GetNetname(),source_pad_group_count=len(g),current_pad_group_counts=sorted({len(lookup[u][0]) for u in g})))
  assert splits==d['original_split_evidence'],'The recorded negative control no longer reproduces'
  assert len(attached)==len(list(b.GetTracks()))==19794 and oa-retired<=attached
  def size(ref,pin):
   q=next(q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==pin);return len(lookup[q.m_Uuid.AsString()][0])
  assert size('PAIR03','1')==size('C71','2')==197 and size('R18','1')==42 and size('U31','12')==33 and size('U48','6')==47 and size('U1','27')==size('R4','1')==3
  assert b.GetConnectivity().GetUnconnectedCount(False)==len(current)-188==12 and len(current)==len(original)==200
  for g,(uid,items) in original.items():
   if aa[uid].GetNetname()!='COL_05_B':assert g<=lookup[uid][0] and items<=lookup[uid][1]
  proof.append(dict(native_opens=12,physical_opens=12,old_column_split=splits,all_source_groups_preserved=False,selected=False))
 assert source.sha(source.OUTPUT)==before==source.BOARD_SHA
 result={'SPDX-License-Identifier':'CERN-OHL-S-2.0','status':'PASS_NEGATIVE_CONTROL_REJECTED_TOPOLOGY','source_sha256':before,'three_refills':proof,'retained_source_items':19652,'explicit_retirement':list(retired),'hole_audit':holes,'pcb_written':False,'selected':False,'fabrication_release_allowed':False}
 out=source.ROOT/'hardware/coupon/rev-a/build/column-latch-12-discovery/partial-negative-control.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n');print('Three RAM refills reproduce the rejected12-open topology:original17-pad column is split1+16; LAT3/GND197 and zero orphans do not excuse it. Source unchanged; no PCB written.',flush=True)
if __name__=='__main__':main()
