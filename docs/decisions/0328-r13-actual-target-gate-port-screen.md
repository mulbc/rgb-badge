<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0328: Screen every actual PAIR08 gate port for R13 access

Date: 2026-12-02
Status: Accepted for bounded RAM discovery only.

ADR0327 finds484 supported power and107 supported R13-gate capture
positions, but zero across the625 sampled gate-body offsets within0.30 mm.
The exact body centre conflicts with column Cu and original holes. No lower
count or complete route is inferred and no hole exception is introduced.

Keep the exact R13 pose, every source Cu/other482 pose and ADR0327 limits.
Expand only the target capture screen to actual original PAIR08 pads5 and6:
perimeter pad centres within0.30 mm at0.025 mm steps, and the large gate
body within0.65 mm X/0.40 mm Y at0.025 mm steps. Require actual native
pad contact, a clear ordinary B lead to that exact original pad when needed,
and all original/new copper and drill guards. It remains one target B/In4
capture, three B/In4 captures total, with at most two additional supported
In3/In4 accesses. No source retirement or package/pin/net/profile/current
change. All16-open/full-source-group/retained-Cu and later exact104/
replay/inverse/fault/source/visual/Gate A gates remain. No PCB write.
