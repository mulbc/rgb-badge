<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0385: Compare a full-span column detour around the retained latch route

Date: 2026-12-04
Status: Accepted for ignored RAM-only coupled completion; unselected.

The0384 fine-access trial establishes a copper/drill-clear LED_LAT join
while retaining the two fine-access column leads,but fails to reconnect
COL_05_B within2000000 states. PAIR03 ground remains split. Its13-open
intermediate is not a successor to the selected12-open source. No PCB is
written or selected; all candidate Cu stays in an ignored RAM recipe.

Retain that ordinary-width LAT/access geometry provisionally and compare
COL_05_B detours with at most two0.50/0.30 mm full F/B plated through vias.
They meet the unchanged project's0.50 mm via/0.30 mm drill/0.10 mm annular
floors; they are not a controlled-fabricator approval. Screen every copper
layer,actual original/new hole and actual board edge. Use the unchanged
0.20 mm foreign-Cu/0.25 mm hole-edge/0.50 mm copper-edge clearances and
0.751 mm conservative board-centre inset. No close full-span drill pair
gets a disjoint-projection or aligned-stack exception. Restrict full-span
holes to COL_05_B; do not introduce LAT through holes or alter any rule.

Use the0383 full physical graph and2000000-state bound in each direction,
with F/B edges only for this column. Keep column30 mm,LAT180 mm and
combined-ground220 mm bounds,all existing supported outer/core ceilings,
only the exact single retired In4 segment,and every other19652 source
Cu/200 original pad groups/483 parts/profiles. Then complete the bounded
0384 ground restoration. Require11 matching opens,all197 ground pads,
full original column/LAT/CC1/CC2/supply groups and zero orphans before any
PCB write or frozen complete-plan qualification. Exact104,replays,inverse
retirement/source geometry proof,fault/source/visual gates and separate
selection remain mandatory. Current/logic/protection and all electrical/
thermal/process/fit/controlled-stack/541 historical centre-via/Gate A
holds remain unchanged; fabrication is prohibited.

Also compare joining actual retained column-main Cu at x≤77 mm rather
than its nearest crowded In4 endpoint. This changes only target sampling,
not the original pad groups or allowed geometry. Use the provisional LAT
route with the three-track B ground restoration as input. All new/source
interaction and complete original-group/Cu checks must pass again; a prior
plane contact is not presumed valid after rerouting the column.

Compare the same bounded target graph with F.Cu preferred in the search
cost (one per unit,F;five,other layers),weighted heuristic6. This is a
search-order experiment only,no optimality or electrical claim. Every
physical/source/length/hole/qualification condition above remains mandatory.
