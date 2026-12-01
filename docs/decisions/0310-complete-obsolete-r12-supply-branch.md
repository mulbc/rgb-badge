<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0310: Complete the obsolete R12 supply branch retirement

Date: 2026-12-01
Status: Accepted for corrected RAM and ignored PCB qualification only.

The first ADR0309 prototype preserves all groups but has105 findings:
the original104 plus dangling In3/In4 via27f91469-cc9f-585a-9af4-cafd6dfd473c
at42.75,5.75 mm. Reject it; do not waive the finding. Preserve its exact
first plan and ignored prototype/report. Source19 remains unchanged.

The before-omission source catalogue proves exactly two original supported
outer microvias form the obsolete private supply branch at42.75,5.75:
In3/In4 `27f91469-cc9f-585a-9af4-cafd6dfd473c` and In4/B
`074449de-8b8d-5b72-82ff-e882badd68f5`, both0.30/0.10 mm. Outside
contacts are only R12.1 and two retained In3 VLED tracks; no other pad,
zone or branch retires. Keep both original tracks fixed and attached to
VLED41, and restore R12.1 through the actual new B source contact.

Freeze `mechanical/review/r12-gate-complete-plan.json` SHA-256
`feec3b092c896644044ab54d4be80ef1057b811badcba1e0b78e523071d0b877` before corrected PCB writes. The same exact R12 pose/pin transform
and one gate lead remain. Require corrected RAM18 opens/all207 old groups,
19476 retained attached source Cu/no orphans, VLED41/GND197/USB32/gate4,
then ignored prototypes and every original qualification gate. No new hole,
centre-via retirement, rule/current/part/width/clearance or profile change.
Exact original104, independent replays, byte-exact inverse/nine zone XORs,
fault/source/native visual checks still precede separate selection.550
historical unsupported centres and every existing Gate A/fabrication hold
remain; no fabrication release.
