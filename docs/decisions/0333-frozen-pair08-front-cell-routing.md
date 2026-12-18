<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0333: Freeze the complete PAIR08 front cell for native qualification

Date: 2026-12-02
Status: Accepted for ignored PCB qualification only.

The bounded RAM candidate has16 matching native/physical opens, all205
prior pad groups,19221 retained attached source Cu, GND197/VLED42/USB32,
row18/selector3/gate4 and no orphans. Original/new conductor and mutual
hole checks pass. The row route finds an actual retained through-hole in109
states. Selector F/In2-only searches each hit100000 states; the permitted
four-layer graph reaches actual retained In1 Cu in713 states, without any
new centre/mechanical hole or unsupported capture.

Freeze mechanical/review/pair08-front-cell-routing-plan.json SHA-256
`2360fcfb83003894f623f99ac6591647f135bf4aaab69fe5c7967cc1873a9d8d` before any PCB write.
Retire exactly the nine original catalogued private Cu; retain every GND/
VLED item and source bridge. Move only the exact three front poses and add
27 Cu:23 ordinary0.20 mm tracks and four supported0.30/0.10 upper microvias.
Total new conductor length is16.95806603612063 mm. Retain546 historical
unsupported centre microvias; no package/pin/net/profile/rule/current change.

Require four stable prototype fills and two independent three-fill public
replays, all205 groups and19221 retained attached Cu, exact original104
finding payloads (only original PAIR08 own-pad pairs may follow its exact
independent pose), source identities/fields/independent pad transforms,
full front courtyards, all new Cu/source and hole guards, byte-exact inverse
and nine empty integer zone XORs, deliberate faults, source checks and
native visual qualification. Selected17 remains unchanged until these pass.
All electrical/thermal/timing/part/process/stack/fit/Gate A holds remain;
no fabrication release follows from source qualification.
