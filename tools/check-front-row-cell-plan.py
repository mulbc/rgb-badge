#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen front-cell source, exact Cu ledger and canonical circuit gate."""
import argparse,json,math,runpy
from collections import Counter
from pathlib import Path
import routing_front_row_cell as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_native_opens']==plan['expected_physical_opens']==20 and plan['expected_original_groups_preserved']==210
 assert plan['expected_retained_attached_source_copper']==19256 and plan['expected_copper_items']==19475
 assert plan['expected_historical_unsupported_centre_microvias']==550
 assert {ref:(v['position_iu'],v['orientation_degrees'],v['layer'],v['flip']) for ref,v in plan['poses'].items()}=={'PAIR05':([83400000,13100000],270,'F.Cu','top-bottom'),'R10':([83100000,15100000],0,'F.Cu','top-bottom'),'R26':([83700000,10900000],0,'F.Cu','top-bottom')}
 retired={r['uuid'] for r in plan['retired_copper']};assert len(retired)==111 and set(plan['source_retirement_external_contacts'])==retired
 rows=plan['added_copper'];assert len(rows)==len({r['uuid'] for r in rows})==219
 vias=[r for r in rows if r['signature'][0]=='via'];assert len(vias)==8 and Counter(r['via_type'] for r in vias)=={1:7,3:1}
 stack=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu'];outer={tuple(z) for z in zip(stack,stack[1:]) if list(z)!=['In2.Cu','In3.Cu']}
 for r in rows:
  s=r['signature']
  if s[0]=='track':assert s[7]==200000 and s[6] in stack and r['via_type'] is None
  elif r['via_type']==1:assert tuple(s[4:6]) in outer and s[6:]==[300000,100000]
  else:assert s[4:]==['In2.Cu','In3.Cu',500000,300000]
 power=sum(math.hypot(r['signature'][4]-r['signature'][2],r['signature'][5]-r['signature'][3]) for r in rows if r['role']=='supply_bridge' and r['signature'][0]=='track')/1e6
 assert abs(power-plan['supply_bridge_conductor_mm'])<1e-10 and power<18
 policy.serialized_ledger(board,plan)
 raw=policy.serialized_copper(board);assert len(raw)==19475
 assert sum(n[:2]==['via','micro'] and next(v[1:] for v in n if isinstance(v,list) and v[0]=='layers')==['In2.Cu','In3.Cu'] for n in raw.values())==550
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest and policy.PARENT.with_suffix(ext).read_bytes()==board.with_suffix(ext).read_bytes()
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));data=json.loads(c['CONTRACT'].read_text());c['validate_contract'](data);result=c['compare'](data,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('Front row cell: frozen source/plan/board/profiles, exact219/111 raw Cu ledger, supported new holes, historical550 and canonical circuit pass; native gates remain separate')
if __name__=='__main__':main()
