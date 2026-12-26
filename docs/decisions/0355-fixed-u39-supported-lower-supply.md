<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0355: Fixed U39 supported lower-layer supply discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM discovery only.

ADR0354's current-source B graph exhausts11203 nodes without a supply
join. Its direct C50 template collides with retained ROW_GATE_10/12 Cu.
Keep those conductors and all19124 source Cu,483 poses and203 pad groups.

Extend that same fixed-source search to B/In4 with at most one supported
0.30/0.10 mm B/In4 microvia. Retain x52–60/y13–20,0.025 mm eight-neighbour
steps,100000 states and12 mm total ordinary0.20 mm conductor. Test both
pad-relative and neighbouring global0.025 mm capture coordinates, including
the actual B connection to each off-grid capture. Screen source Cu and pads
on both layers and exact source holes; only supported disjoint spans or
same-net aligned adjacent outer stacks permit close projected drills.

Use actual independently connected main32-pad supply witnesses. No centre
transition, original retirement, part move, other via span, width or rule
change is permitted. No PCB is written. A discovered complete candidate
still needs all203 original groups/all19124 attached source Cu,USB33,
GND197/VLED42,14 matching opens,zero orphans and separately frozen full
plan/native104/replay/inverse/fault/source/visual qualification. Sensor,
bypass,thermal,current,protection,stack,fit and Gate A holds remain unchanged.
