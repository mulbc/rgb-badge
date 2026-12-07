#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen reset source, serialized copper and exact circuit gate."""
import argparse,json,math,runpy
from pathlib import Path
from collections import Counter
import routing_esp_reset as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==10
 assert plan['expected_original_groups_preserved']==199 and plan['expected_retained_attached_source_copper']==19845 and plan['expected_copper_items']==20072
 rows=plan['added_copper'];assert len({r['uuid'] for r in rows})==227
 assert Counter(r['via_type'] for r in rows)=={None:208,1:16,3:3}
 for r in rows:
  s=r['signature'];assert s[1] in ['ESP_EN','GND','+3V3_APP']
  if r['via_type'] is None:assert s[0]=='track' and s[7]==200000 and s[6] in ['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
  else:
   assert s[0]=='via'
   if r['via_type']==1:assert s[4:6] in [['F.Cu','In1.Cu'],['In1.Cu','In2.Cu'],['In3.Cu','In4.Cu'],['In4.Cu','B.Cu']] and s[6:]==[300000,100000]
   else:assert r['via_type']==3 and s[4:]==['In2.Cu','In3.Cu',500000,300000]

 length=sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None)/1e6
 assert abs(length-plan['conductor_mm'])<1e-10 and length<215
 assert plan['source_port']==['U51','3'] and plan['target_port']==['C5','1']
 policy.serialized_ledger(board,plan);assert policy.fixed_structure(board)==policy.fixed_structure(policy.PARENT)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest
 raw=policy.serialized_copper(board);assert len(raw)==20072
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==541
 firstpath=policy.ROOT/'mechanical/review/esp-reset-routing-first-plan.json'
 assert policy.sha(firstpath)=='cfa79b6dead283b645a73854407d9b880dbd2d1535123f25c41f5609d462dc59'
 assert json.loads(firstpath.read_text())['added_copper']==rows
 for name,digest,count in [('esp-reset-partial-plan','29a4d61523e09b66ec0542adaec0355d88a66fc8192ab8b1422de418897932f2',186),('esp-reset-retained-ground-rejected-plan','06683d6de5151bdde19f761d4c09f70035e1fc216dbce8327b1e292e0d3a0b57',244)]:
  path=policy.ROOT/('mechanical/review/'+name+'.json');assert policy.sha(path)==digest;study=json.loads(path.read_text());assert len(study['added_copper'])==count and study['selected'] is study['fabrication_release_allowed'] is False
 per_net={n:sum(math.dist(r['signature'][2:4],r['signature'][4:6]) for r in rows if r['via_type'] is None and r['signature'][1]==n)/1e6 for n in ['ESP_EN','GND','+3V3_APP']}
 assert all(abs(v-plan['per_net_conductor_mm'][n])<1e-9 for n,v in per_net.items())
 assert per_net['ESP_EN']<180 and per_net['GND']<=15 and per_net['+3V3_APP']<=15
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));contract=json.loads(c['CONTRACT'].read_text());c['validate_contract'](contract);result=c['compare'](contract,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('Reset: frozen source/plan/board/profiles, all19845 original Cu/483 parts, exact227 additions, supported new holes, historical541 and exact circuit pass; native gates remain separate')
if __name__=='__main__':main()
