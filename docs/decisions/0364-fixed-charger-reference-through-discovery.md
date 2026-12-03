<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0364: Fixed charger-reference through-via discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

Both0363 B/In4 directions reach400000-state bounds without a join. Preserve
these rejections and all19161 original Cu/483 fixed parts/202 groups.

Probe a separate B/F topology for CHARGER_EN2 with at most two complete
0.50/0.30 mm through vias. This profile is already in the corrected stack
planning target. Screen the actual via pad against every physical copper
layer and every original drill; no disjoint-span or aligned-hole exception
can apply to a new full-span through hole. Ordinary0.20 mm tracks remain.

Keep0363 board rectangle,0.025 mm grid,80 mm actual-target endpoint radius,
400000 expanded states per direction, heuristic weight2 and120 mm conductor
cap. Full-span hole centres additionally remain within the existing eroded
native board outline. No other via span, source retirement, part move or
threshold/current/protection/rule/profile/zone change is permitted.

No PCB is written. RAM acceptance requires all202 original groups/all19161
attached source Cu,GND197/VLED42/USB33,gauge source2,full three-pad
CHARGER_EN2,13 matching opens and zero orphans. Every source/mutual Cu/hole,
native104,replay,inverse,fault,source and visual gate precedes any selection.
All analog-noise/shunt-load/transient,return,electrical,process,stack,fit and
independent Gate A holds remain; no hardware or fabrication claim.

Both weight2 directions reach the400000-state bound without a join. The
reverse search tests29123 through-via candidates and6696 clear source Cu
and source holes; failure is not an empty-access proof. Permit one weight6
attempt per direction under the same state, geometry, count and preservation
bounds. This changes search ordering only and makes no optimality claim.

Both weight6 four-neighbour attempts also reach their state bounds without
a join. Permit one eight-neighbour attempt per direction on the same0.025 mm
grid and geometry bounds. Every diagonal edge must undergo exact native
screening even when both coarse endpoints are clear. Charge diagonal length
by sqrt(2), and divide the four-neighbour empty-grid heuristic by sqrt(2)
before weighting. Require full merged-conductor native clearance in RAM;
neither the graph refinement nor a lower raw counter waives any gate.
