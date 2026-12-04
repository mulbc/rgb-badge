#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Portable scope seal for unselected next-routing discovery."""
import json
from pathlib import Path
import routing_r12_gate as source
PLAN=source.ROOT/'mechanical/review/next-routing-discovery-plan.json'
PLAN_SHA='2d4752c3931b34b63f05cd2c52a88d5077cbb8c9acf946932f62e5061d2e61c2'

def load_plan():
 assert source.sha(PLAN)==PLAN_SHA and source.sha(source.OUTPUT)==source.BOARD_SHA
 plan=json.loads(PLAN.read_text());assert plan['source_sha256']==source.BOARD_SHA and plan['source_native_opens']==plan['source_physical_opens']==18 and plan['source_groups']==206 and plan['source_copper']==19476
 assert all(plan[k] is False for k in ['selected','pcb_written','fabrication_release_allowed'])
 front=plan['front_cell'];assert front['retirement_allowed'] is front['routing_allowed'] is False and set(front['poses'])=={'PAIR09','R14','R30'}
 bottom=plan['bottom_pair09'];assert len(bottom['retired_copper'])==len({r['uuid'] for r in bottom['retired_copper']})==13 and set(bottom['original_contacts'])=={r['uuid'] for r in bottom['retired_copper']}
 assert bottom['complete_restoration_found'] is False and bottom['power_capture_options']==0
 assert plan['r13']==dict(tested_poses=24684,counts=dict(courtyard=24442,pad_copper=242),complete_pose_count=0)
 for ext,digest in source.PROFILES.items():assert source.sha(source.OUTPUT.with_suffix(ext))==digest
 return plan
if __name__=='__main__':
 load_plan();print('Next routing discovery: frozen18-open source, unselected scope and exact original-contact catalogue pass; native geometry remains separate')
