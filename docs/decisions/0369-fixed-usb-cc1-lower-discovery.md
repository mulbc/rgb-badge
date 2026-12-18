<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0369: Fixed USB CC1 lower-layer discovery on the13-open source

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

Use selected13-open source SHA
88baa513344070a03a8d993b23ac318a14b6916b3f5b3f6002bf82be1e5788a7.
U31.1 is isolated USB_CC1; original J1.A5/U33.4 is its complete two-pad
target group. USB_CC2 remains a separate complete three-pad group. Retain
all19268 original Cu,483 fixed parts,201 groups and every current rule.

Re-rendered manufacturer pin/land/stencil pages before discovery:
- TI TUSB320LAI SLLSEQ8D pages3/36/37, cached SHA
  62f7b3f65338e25ebd6fd46ef04474ba806b06b1cc04bc0b3d7b8191b01ca87d;
  pin1 CC1,pin2 CC2,unchanged RWB0012A lands/stencil.
- TI TPDxE05U06 SLVSBO7O pages4/29, cached SHA
  798ab5d3cf58d18abb1de446de304b402e794f10dbdba0d04bc40ea256002df8;
  exact base TPD4E05U06DQAR, DQA0010A, pin4 D2+ on CC1,pin5 D2− on CC2.
  No .B-suffix/DQA0010B substitution.
- Owner GCT USB4505 A2 sheets1/2, cached exact bytes SHA
  b1ea604d8e579ee60bf3db78fc55a300bc107cb3bdb3ac3e6c881955898b52ad;
  A5 CC1,B5 CC2,unchanged03-0-A and0.80 mm drawing target.

Probe ordinary0.20 mm B/In4/In3/In2 routes, at most ten supported
0.30/0.10 mm outer microvias and two offset0.50/0.30 mm In2/In3 buried
mechanical vias. No centre microvia or mixed-drill colocation. Native
source/new/own-pad Cu and every source/new drill rule remain unchanged.
Use x25–109/y0.7–31.8 mm,0.025 mm eight-neighbour grid,600000 expanded
states per direction, weight6 with scaled empty-grid heuristic,100 mm
actual target radius and140 mm maximum total conductor. Every diagonal
and merged segment requires exact native screening. No F/In1 or through
route in this topology; an actual retained target-group Cu witness is required.

No PCB,source retirement,part move,pad/pin/net/rule/profile/zone/current/
protection/default-off/NTC/timer or firmware permission change. No CC1/CC2
merge or VCONN role change. Native refill must preserve every201 prior group
and all19268 attached original Cu,APP47/GND197/VLED42/USB33/gauge2/reference3,
complete CC1/CC2 groups of three pads,12 matching opens and zero orphans.
Record and reject every split-group candidate without writing a PCB.

ADR0123's old source lost APP/battery groups and used invalid coincident
mixed-drill transitions; none of that geometry or its exceptions is adopted.
All exact104/replay/inverse/fault/source/visual gates require a separate full
plan before PCB qualification/selection. Type-C/ESD/attach/partial-power,
return,electrical,controlled-stack/process/fit and independent Gate A holds
remain; no hardware or fabrication release claim.
