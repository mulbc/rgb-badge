<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0346: Correct the front-cell supply capture before RAM restoration

Date: 2026-12-02
Status: Accepted for corrected RAM-only discovery.

The ADR0345 fixed assembly is rejected before refill: its VLED F/In1 via
at86.15,10.525 conflicts with original In1 ROW_SEL_01 track
01f352b7-9234-5aa5-8a13-e5142245c729 at y10.75. No PCB was written.
Moving that via upward within the transistor's pad would encroach on its
foreign row body pad, so use the separate R9 supply pad instead.

Freeze mechanical/review/pair04-front-power-capture-discovery-plan.json
SHA-256 `fb517f8bfae900733a901862162a071cd945b68e654d82bb322328c57c0b65a8`. Keep the exact
109 retirement catalogue, source poses/identities, seven-item offset selector
cohort and all original restoration bounds/gates. Change only the VLED upper
capture to86.0,11.725 with one ordinary0.125 mm long F lead from R9.1 at
86.0,11.6. Do not narrow copper, change current/profile rules or waive any
source/foreign-pad/hole check. The prior conflicting plan remains frozen.

Every ADR0345 source/mutual-Cu/hole and15-open/full204-group/19046-retained-
Cu/exact104/replay/inverse/fault/source/visual gate remains unchanged. No
PCB write, source selection or fabrication release follows from this correction.
