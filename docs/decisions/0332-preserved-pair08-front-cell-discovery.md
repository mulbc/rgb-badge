<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0332: Preserve source bridges during front PAIR08 cell restoration

Date: 2026-12-02
Status: Accepted for bounded RAM discovery only.

The ADR0331 R9 screen rejects all2178 poses (924 courtyard/1254 pad Cu).
The independent three-part front placement is clear. Freeze the exact
PAIR08/R13/R29 poses, numbered pads, source identities and nine typed
private Cu retirements with their original per-layer contacts in
mechanical/review/pair08-front-cell-discovery-plan.json SHA-256
`4ec85b29fa577993911a3d31ff7dad6d46f4d4c015abc9c23c38e09b9ec52238`.
Recheck the native source catalogue before omission. Retain all19221 other
source Cu, including every GND and VLED item and R13's original two-item
supply bridge. R29 is exact100k ERJ2RKF1003X; R13 is exact1k ERJ2RKF1001X.
No package, pin, current, default-off, profile or rule change is permitted.

Try the ten translated fixed front-cell conductors, then bounded ROW/SEL
restoration on F/In1/In2/In3, x76–92/y9–22 mm, graph steps0.05/0.025 mm,
100000 states/net/step and25 mm/net. Allow at most eight supported0.30/0.10
outer microvias and one0.50/0.30 In2/In3 mechanical via; no centre microvia.
Source/new and mutual new-hole checks remain mandatory, as do all actual
front courtyards and ordinary0.20 mm Cu/clearance. No own-pad exceptions
for new Cu. A plane contact needs an actual original/current filled polygon
and retained original Cu witness. No further retirement is inferred from a
dangling branch: separately catalogue and freeze it before omission.

A complete restoration must preserve all205 source pad groups, all retained
attached source Cu, GND197/VLED42/USB32, row18/selector3/gate4, no orphans
and16 matching native/physical opens. Only a separately frozen complete
plan may proceed to ignored PCB writes, exact104 native DRC, deterministic
replays, inverse, fault, portable-source and visual qualification. Selected17
and all546 historical centre-via/process/electrical/Gate A holds remain.
