<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0324: Freeze the complete front PAIR09 cell before PCB qualification

Date: 2026-12-01
Status: Accepted for ignored PCB qualification only.

The corrected RAM restoration has17 matching opens, all206 prior groups,
19205 retained attached source Cu, GND197/VLED42/USB32, ROW18/selector3/
gate4 and no orphans. Exact source/new copper and supported source/new
hole checks pass. The ROW front-only coarse graph exhausts25868 states;
its fine graph reaches100000 states without a route. A supported upper
escape restores ROW in968 coarse states. Selector restoration in1578
coarse states uses an aligned supported upper stack, avoiding the earlier
rejected too-close staggered-via pair. No clearance or hole waiver is used.

Freeze mechanical/review/pair09-front-cell-routing-plan.json SHA-256
`717ca06c3549662f0124252902ad2b7fab5aefc3a9ef75bcb2f481b4205dfa18` before any PCB write. The exact three front poses,
271 typed private retirements, all original contacts and six retained shared
ground items are frozen. Add exactly25 Cu:19 ordinary0.20 mm tracks and
six supported0.30/0.10 outer microvias. No new centre or mechanical via.
Four old private centre microvias retire;546 historical centres remain held.

Require four stable prototype fills, two independent three-fill public
replays, exact original104 finding payloads (only unchanged PAIR09 own-pad
pairs may follow its exact independent pose), exact identities/pin transforms/
nonconductor declarations/source profiles, full front courtyards, every
source-group/Cu/new-Cu/hole guard, byte-identical inverse/nine empty zone
XORs, deliberate faults/source/native visual review before separate selection.
Canonical18 stays selected until all gates pass. No current/default-off/
package/profile/rule changes or fabrication release. All electrical/timing/
thermal/part/process/stack/fit/independent Gate A holds remain.
