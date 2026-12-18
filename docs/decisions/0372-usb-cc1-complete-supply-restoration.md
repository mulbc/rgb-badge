<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0372: Complete supply restoration around the rejected CC1 path

Date: 2026-12-03
Status: Accepted for bounded additive RAM restoration only; no PCB.

The frozen310-item full-stack candidate passes actual source/new Cu and
hole screening but is rejected. It uses seven mechanical cores,exceeding
0371's two-core count bound,and splits VLED42 into38+2+2 and USB33 into
31+1+1,with six original USB Cu unattached. Replayed native17/physical16
is not progress. Its full ledger is
mechanical/review/usb-cc1-full-stack-discovery-plan.json, SHA
bde37b8171544aec2e6a512c97e7677f9396d123f5f07e83ed6d4d0488d438f2.

Permit RAM-only additive restoration on an exact replay of this rejected
ledger over the immutable13-open source. Retain all19268 original Cu and
all310 proposed items. Restore the complete original VLED42 and USB33 groups,
including every old source Cu and the padless six-item USB branch at42.75,
10.05–11.05. Do not remove those original items to hide the orphan count.
All other current pad groups must survive after every proposed join.

First probe ordinary0.20 mm F VLED connections in x78–90/y8–24 mm between
the actual PAIR04/R9 and PAIR05/R10 islands and the original main group.
No new hole in this first phase. Subsequent USB restoration may use ordinary
B/In4/In3/In2/In1/F conductors,only supported0.30/0.10 mm outer microvias
and offset0.50/0.30 mm mechanical cores. No new through or centre microvia,
mixed-drill alignment,unsupported legacy-hole exception or width/rule change.

For the complete coupled study replace only the previous count ceiling
with at most16 new outer microvias/eight new mechanical cores,including
the frozen310-item basis. The seven existing proposed cores already pass
the unchanged individual profile/physical drill rules; count widening adds
no fabrication-process or clearance exception. Keep the CC1 signal below
140 mm and all new combined conductor below180 mm. At most600000 expanded
states per restoration join,0.025 mm eight-neighbour steps and exact native
diagonal/merged Cu and all source/new holes. Actual retained Cu/pads or
individually witnessed original filled components are required endpoints.

Preserve every201 original group/all19268 attached source Cu,483 fixed
parts,APP47/GND197/VLED42/USB33/gauge2/reference3,separate full three-pad
CC1/CC2 groups,12 matching opens and zero orphans. No source retirement,
part/pad/pin/net/profile/zone/threshold/current-limit/protection/permission
change. Added supply Cu is continuity evidence only; its load-sharing,
return and current capacity remain unqualified. Require a separately frozen
complete plan and exact104/replay/inverse/fault/source/visual gates before
PCB selection. All Type-C/ESD/electrical/stack/process/fit/Gate A holds remain.

The first F-only VLED graphs exhaust33128/2561/441725 states without a
join; no added Cu is selected. Permit a separate F/In1 VLED restoration
within the same x78–90/y8–24 rectangle,with at most four additional supported
F/In1 microvias and the unchanged total16/eight hole ceilings. Targets may
include actual current VLED filled components witnessed by retained original
Cu belonging to the intended target group. Require actual original/current
individual polygon contacts in any later full plan; a zone label alone is
insufficient. Retain the rejected310-item basis and all original items.
