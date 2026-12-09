#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen heartbeat source, serialized copper and exact circuit gate."""
import argparse,json,math,runpy
from pathlib import Path
from collections import Counter
import routing_heartbeat as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==9
 assert plan['expected_original_groups_preserved']==198 and plan['expected_retained_attached_source_copper']==20072 and plan['expected_copper_items']==20245
 rows=plan['added_copper'];assert len({r['uuid'] for r in rows})==173
 assert Counter(r['via_type'] for r in rows)=={None:145,1:22,3:6}
 for r in rows:
  s=r['signature'];assert s[1] in ['DISPLAY_HEARTBEAT']
  if r['via_type'] is None:assert s[0]=='track' and (s[7]==200000 or s==plan['exact_neck_signature']) and s[6] in ['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
  else:
   assert s[0]=='via'
   if r['via_type']==1:assert s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
   else:assert r['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]

 length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<215
 assert plan['source_port']==['U48','2'] and plan['target_port']==['R103','1']
 policy.serialized_ledger(board,plan);assert policy.fixed_structure(board)==policy.fixed_structure(policy.PARENT)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest
 raw=policy.serialized_copper(board);assert len(raw)==20245
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==541
 first=policy.ROOT/'mechanical/review/heartbeat-routing-first-plan.json';assert policy.sha(first)=='394051251b1bbecc31825f72119dbfc0044ca46f9edb499a76a7f1e0aa442f3c' and json.loads(first.read_text())['added_copper']==rows
 assert plan['exact_neck_signature']==['track','DISPLAY_HEARTBEAT',110000000,27750000,110000000,27250000,'B.Cu',120000]
 assert sum(r['signature']==plan['exact_neck_signature'] for r in rows)==1 and length<180
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));contract=json.loads(c['CONTRACT'].read_text());c['validate_contract'](contract);result=c['compare'](contract,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('Heartbeat: frozen source/plan/board/profiles, all20072 original Cu/483 parts, exact173 additions/exact local neck, supported holes, historical541 and circuit pass; native gates remain separate')
if __name__=='__main__':main()
