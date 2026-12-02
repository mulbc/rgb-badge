<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0330: Expand the bounded R13 target surface fan-out

Date: 2026-12-02
Status: Accepted for bounded RAM discovery only.

ADR0329's2 mm target fan-out graph exhausts5239 states without a supported
capture. This is a bounded failure, not a proof that all surface access is
impossible. Keep all source/part/pin/copper/hole constraints unchanged.

Permit at most4 mm ordinary0.20 mm B target fan-out within x76.5–82 /
y13.5–19 mm, starting at an actual original PAIR08 gate pad or strap.
Keep0.025 mm steps/100000 states. The complete gate route remains at most
10 mm within x75–82/y13.5–20 mm. At most the same three B/In4 and two
optional In3/In4 supported captures are permitted; no extra hole count,
source retirement, new centre/mechanical via or rule/profile/current change.
Every source/mutual Cu, drill and actual endpoint-contact check remains.
All16-open/all205-group/all19230-retained-Cu and later exact104/replay/
inverse/fault/source/visual/Gate A requirements remain. No PCB write.
