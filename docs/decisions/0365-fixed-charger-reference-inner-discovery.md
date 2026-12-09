<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0365: Fixed charger-reference lower-inner discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

The0363 outer routes and0364 four-neighbour through routes reach their
state bounds without a join. The eight-neighbour forward through route
also reaches its bound; no source PCB or qualification hold changes.

Probe a separate CHARGER_EN2 B/In4/In3/In2 topology within x78–110/y0.7–27
mm, retaining both actual endpoint groups. Ordinary0.20 mm tracks only;
at most six0.30/0.10 mm outer microvias and two offset0.50/0.30 mm buried
In2/In3 mechanical vias. No F/In1 Cu, through hole or centre microvia.
All source/new hole rules apply; no aligned mechanical or unsupported
historical span exception. Keep0.025 mm eight-neighbour graph,400000
expanded states per direction, weight6 with the scaled four-neighbour
empty-grid heuristic,120 mm conductor and exact native diagonal screening.

Retain every19161 original conductor,483 fixed parts,202 pad groups,
board/zone/profile/rule/net/pin/threshold/current/protection boundary.
Preserve GND197/VLED42/USB33 and gauge source2, including every retained
attached source Cu. A candidate must join all three actual reference pads
with13 matching opens and zero orphans. Native refill that splits any
original group is rejected; retain its exact RAM conductor ledger for
diagnosis without writing a PCB. No partial count or net label is progress.

All merged-Cu and source/mutual-hole checks precede any complete RAM claim.
A separate frozen full plan and exact104/replay/inverse/fault/source/visual
gates precede PCB selection. All analog-noise/shunt-load/transient,electrical,
return,thermal,process,stack,fit and independent Gate A holds remain.
