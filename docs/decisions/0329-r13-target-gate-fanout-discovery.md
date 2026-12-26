<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0329: Study a short surface fan-out from the actual PAIR08 gate

Date: 2026-12-02
Status: Accepted for bounded RAM discovery only.

ADR0328 finds no legal supported target capture on the sampled actual gate
pads, even with the enlarged body bounds. Original column Cu and holes
remain fixed; no unsupported-centre or clearance exception is allowed.

Keep ADR0327's exact R13 pose and all19230 source Cu/other482 poses.
Permit a target gate B fan-out from any actual original PAIR08 gate pad5/6
to a supported0.30/0.10 B/In4 capture outside the pad. Require the ordinary
0.20 mm surface lead to physically touch the exact original pad or connected
gate strap. Use x77–81.5/y14–18.5 mm, at most2 mm B conductor from its
actual source gate pad,0.025 mm eight-neighbour steps and100000 nodes.
The whole gate route may use x75–81.5/y14–20 mm and at most10 mm Cu;
power bounds remain unchanged. Actual source/mutual Cu and original/new
drill checks apply to every point, edge, merged segment and capture.

The target remains one B/In4 capture (three total with R13 power/gate), with
at most two supported In3/In4 accesses if needed. No source retirement,
centre/mechanical hole, package/pin/net/current/default-off/profile/rule
change or PCB write. Require16 matching opens and all205 original groups/
retained Cu, GND197/VLED42/USB32/gate4/no orphans, then all separately
frozen full PCB qualification and Gate A gates before selection.
