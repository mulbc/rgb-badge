<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0327: Restore R13 through supported lower access while preserving its bridge

Date: 2026-12-02
Status: Accepted for bounded RAM routing discovery only.

ADR0326's exact R13 B76.95,18.7/0 pose passes actual courtyards and both
moved pads. The R9 first pose hits retained ROW04 through via642e420b-
6171-523e-af5e-ae5a512f8a23 and is rejected. Prioritize exact existing
ERJ2RKF1001X R13,1k1%, without changing package/fields/pins or current/
default-off limits. Selected source17 SHA remains
61744edf28774e07172df93846349c3878d422015775419193c4e5fbcfde31f7.

Keep every19230 original Cu and every other482 pose fixed. In particular,
retain and catalogue original R13 supply track3133ddc5-af09-5df1-b1e1-
d5909c1f2fff and B/In4 capture7878a244-3c60-5c20-9f52-3175773ca8ce:
they form an original supply bridge beyond the moving pad, not an authorized
private retirement. No source Cu may retire in this study.

Study at most three supported0.30/0.10 B/In4 captures: on actual new R13
power76.45,18.7, gate77.45,18.7 and the actual PAIR08 gate body79.75,16.0.
If exact captures fail, sample offsets within0.30 mm in0.025 mm steps,
requiring actual pad contact and ordinary B access leads. Restore power to
real retained main VLED Cu and gate to the actual original three-pad target
through ordinary0.20 mm In4 conductors. Permit at most two additional
supported0.30/0.10 In3/In4 accesses if needed; no new centre/mechanical via.
Use x75–81/y15–20 mm eight-neighbour0.050 mm graphs (0.025 refinement
after failure), at most100000 states/net and10 mm conductor/net. Check all
source/new/mutual Cu and unchanged0.25 mm original/new drill policy; no
unsupported-centre exception. No profile/rule/value/net/package change.

Require16 matching opens, all205 prior groups and every19230 original Cu
attached, GND197/VLED42/USB32 and complete gate7 four-pad group, with
zero orphans in RAM before freezing any PCB plan. Every PAIR05/09 source
row/selector/gate group must survive. Native exact104/replay/inverse/fault/
source/visual and all electrical/timing/thermal/part/process/stack/fit/Gate A
qualification remain mandatory before selection. No PCB write or fabrication.
