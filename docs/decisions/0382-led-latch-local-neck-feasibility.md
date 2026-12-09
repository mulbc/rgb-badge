<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0382: Compare a strictly local LED latch signal neck in RAM

Date: 2026-12-04
Status: Accepted for ignored feasibility only; no rule or PCB selection.

The0381 exact0.005 mm ordinary-width B.Cu graph exhausts7038 reachable
points. No reachable0.30/0.10 mm B/In4 capture clears foreign copper,
even before drill screening; permitting supported disjoint drill spans
changes nothing. Recorded blockers include retained LED_SIN,LED_SCLK,
COL_05 and CHARGER_EN2 Cu. Do not describe this finite local result as a
proof for arbitrary geometry or quietly narrow a production rule.

Compare only a0.12 mm LED_LAT B.Cu neck within the actual fixed U1 B.CrtYd,
maximum2.0 mm conductor,from actual U1.27 to a clear supported0.30/0.10 mm
B/In4 capture. Use0.005 mm eight-neighbour steps,x83–84.5/y8–10 mm and
100000 states. Keep0.20 mm actual foreign-Cu clearance and0.25 mm physical
hole clearance,all existing parts/poses/Cu and every supported-span rule.
Require the entire neck's copper to stay inside that courtyard. This is
a digital signal geometry study,consistent with the existing0.12 mm LED_SOUT
process study; it changes no LED/USB/battery/regulator current or logic.
Timing,edge/noise/return,current/process/assembly and Gate A qualification
remain open. No global signal-width or clearance exception is authorized.

A clear neck remains a partial unselected access. Any subsequent full route
uses ordinary0.20 mm Cu outside the frozen neck and all0378 source,
11-open/zero-orphan and qualification gates. A complete frozen plan must
explicitly inventory the neck and proposed exact U1-courtyard/LED_LAT/B-only
0.12 mm width rule before an ignored PCB; no rule is changed by this RAM
comparison. Native exact104 findings and fault guards must enforce both
the physical neck geometry and every unchanged default width/clearance.
Separate selection remains required; fabrication remains prohibited.
