#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen usb-cc1 source, serialized copper and exact circuit gate."""
import argparse,json,math,runpy
from pathlib import Path
from collections import Counter
import routing_usb_cc1 as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==12
 assert plan['expected_original_groups_preserved']==201 and plan['expected_retained_attached_source_copper']==19268 and plan['expected_copper_items']==19653
 rows=plan['added_copper'];assert len({r['uuid'] for r in rows})==385
 assert Counter(r['via_type'] for r in rows)=={None:367,1:11,3:7}
 for r in rows:
  s=r['signature'];assert s[1] in ['USB_CC1','VLED','+3V3_USB']
  if r['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[6] in ['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
  else:
   assert s[0]=='via'
   if r['via_type']==1:assert s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
   else:assert r['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]

 length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<180
 assert plan['source_port']==['U31','1'] and plan['target_ports']==[['U33','4'],['J1','A5']]
 policy.serialized_ledger(board,plan);assert policy.fixed_structure(board)==policy.fixed_structure(policy.PARENT)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest
 raw=policy.serialized_copper(board);assert len(raw)==19653
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==541
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));contract=json.loads(c['CONTRACT'].read_text());c['validate_contract'](contract);result=c['compare'](contract,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('USB CC1: frozen source/plan/board/profiles, all19268 original Cu/483 parts, exact385 additions, supported new holes, historical541 and exact circuit pass; native gates remain separate')
if __name__=='__main__':main()
