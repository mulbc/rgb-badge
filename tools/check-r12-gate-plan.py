#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable frozen R12 ledger and canonical circuit check."""
import argparse,json,runpy
from pathlib import Path
import routing_r12_gate as policy

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--board',type=Path,default=policy.OUTPUT);args=ap.parse_args();board=args.board.resolve();plan=policy.load_plan();assert policy.sha(board)==policy.BOARD_SHA
 assert plan['expected_retained_attached_source_copper']==19475 and plan['expected_copper_items']==19476
 assert len({r['uuid'] for r in plan['retired_copper']})==3
 assert set(plan['source_retirement_contacts'])=={r['uuid'] for r in plan['retired_copper']}
 assert sorted(r['signature'][0] for r in plan['retired_copper'])==['track','via','via']
 assert plan['exact_same_width_collinear_capsule_subset'] is True
 row=plan['added_copper'][0];assert row['signature']==['track','ROW_GATE_06',76400000,12800000,75750000,14500000,'B.Cu',200000] and row['via_type'] is None
 policy.serialized_ledger(board,plan)
 for ext,digest in policy.PROFILES.items():assert policy.sha(board.with_suffix(ext))==digest and board.with_suffix(ext).read_bytes()==policy.PARENT.with_suffix(ext).read_bytes()
 c=runpy.run_path(str(policy.ROOT/'tools/check-coupon-study-contract.py'));data=json.loads(c['CONTRACT'].read_text());c['validate_contract'](data);result=c['compare'](data,c['read_board'](board));assert result['historical_legacy_rse_assignments']==[]
 print('R12 gate: frozen source/plan/profiles, exact raw Cu ledger and canonical circuit pass; native geometry gates remain separate')
if __name__=='__main__':main()
