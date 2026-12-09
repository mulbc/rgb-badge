#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen charger-reference source, serialized copper and exact circuit gate."""
import argparse,json,math,runpy
from pathlib import Path
from collections import Counter
import routing_charger_reference as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==13
 assert plan['expected_original_groups_preserved']==202 and plan['expected_retained_attached_source_copper']==19161 and plan['expected_copper_items']==19268
 rows=plan['added_copper'];assert len({r['uuid'] for r in rows})==107
 assert Counter(r['via_type'] for r in rows)=={None:103,1:4}
 for r in rows:
  s=r['signature'];assert s[1]=='CHARGER_EN2'
  if r['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[6] in ['B.Cu','In3.Cu','In4.Cu']
  else:assert r['via_type']==1 and s[0]=='via' and s[2:6] in [[105800000,18275000,'In4.Cu','B.Cu'],[101200000,16600000,'In3.Cu','In4.Cu'],[94475000,13475000,'In3.Cu','In4.Cu'],[93100000,11475000,'In4.Cu','B.Cu']] and s[6:]==[300000,100000]

 length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<120
 assert plan['source_port']==['U38','1'] and plan['target_port']==['R88','2']
 policy.serialized_ledger(board,plan);assert policy.fixed_structure(board)==policy.fixed_structure(policy.PARENT)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest
 raw=policy.serialized_copper(board);assert len(raw)==19268
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==541
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));contract=json.loads(c['CONTRACT'].read_text());c['validate_contract'](contract);result=c['compare'](contract,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('Charger reference: frozen source/plan/board/profiles, all19161 original Cu/483 parts, exact107 additions, supported new holes, historical541 and exact circuit pass; native gates remain separate')
if __name__=='__main__':main()
