#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen vbus-sense source, serialized copper and exact circuit gate."""
import argparse,json,math,runpy
from pathlib import Path
from collections import Counter
import routing_vbus_sense as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==11
 assert plan['expected_original_groups_preserved']==200 and plan['expected_retained_attached_source_copper']==19653 and plan['expected_copper_items']==19845
 rows=plan['added_copper'];assert len({r['uuid'] for r in rows})==192
 assert Counter(r['via_type'] for r in rows)=={None:162,1:20,3:10}
 for r in rows:
  s=r['signature'];assert s[1] in ['VBUS_CONNECTOR','VLED']
  if r['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[6] in ['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
  else:
   assert s[0]=='via'
   if r['via_type']==1:assert s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
   else:assert r['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]

 length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<215
 assert plan['source_port']==['R71','1'] and plan['target_port']==['TP32','1']
 policy.serialized_ledger(board,plan);assert policy.fixed_structure(board)==policy.fixed_structure(policy.PARENT)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest
 raw=policy.serialized_copper(board);assert len(raw)==19845
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==541
 firstpath=policy.ROOT/'mechanical/review/vbus-sense-routing-first-plan.json'
 assert policy.sha(firstpath)=='50db49754c42cb70ed8c33b1293cda71cb2e2f9639fbba906fb132d96fe38dd4'
 first=json.loads(firstpath.read_text());before={r['uuid']:r for r in first['added_copper']};after={r['uuid']:r for r in rows}
 assert len(before)==193 and len(before.keys()&after.keys())==187 and len(before.keys()-after.keys())==6 and len(after.keys()-before.keys())==5
 for uid in before.keys()&after.keys():assert before[uid]==after[uid]
 assert Counter((before[u]['signature'][1],before[u]['via_type']) for u in before.keys()-after.keys())=={('VBUS_CONNECTOR',None):3,('+3V3_APP',None):1,('+3V3_APP',1):2}
 assert plan['local_arch_capture_iu']==[[88700000,22900000],[90000000,22900000]] and all(plan['original_app_via_in4_faces'].values())
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));contract=json.loads(c['CONTRACT'].read_text());c['validate_contract'](contract);result=c['compare'](contract,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('Input sense: frozen source/plan/board/profiles, all19653 original Cu/483 parts, exact192 additions, supported new holes, historical541 and exact circuit pass; native gates remain separate')
if __name__=='__main__':main()
