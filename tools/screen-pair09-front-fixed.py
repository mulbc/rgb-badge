#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the incomplete fixed front-cell RAM stage; no PCB output."""
import json
import routing_pair09_front_discovery as policy
state=policy.build_fixed();policy.BUILD.mkdir(parents=True,exist_ok=True)
(policy.BUILD/'public-front-fixed.json').write_text(json.dumps(state['result'],indent=2)+'\n')
print(state['result'],flush=True)
