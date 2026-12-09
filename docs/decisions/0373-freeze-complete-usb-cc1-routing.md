<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0373: Freeze the complete CC1 and supply-restoration candidate

Date: 2026-12-04
Status: Accepted for ignored PCB qualification only; unselected.

The0372 combined RAM candidate restores VLED42,all USB33 and every original
attached conductor,including the six-item USB branch. R61's final lower-layer
bridge restores its isolated supply. Both native and independent physical
counts are12,with all201 source groups/all19268 original Cu preserved,
APP47/GND197/VLED42/USB33/gauge2/reference3,separate three-pad CC1/CC2 and
zero orphans. All483 parts,pads,fields,nets and poses stay fixed.

Freeze mechanical/review/usb-cc1-routing-plan.json before any PCB write.
Source is exact13-open SHA
88baa513344070a03a8d993b23ac318a14b6916b3f5b3f6002bf82be1e5788a7.
Add366 Cu:348 ordinary0.20 mm tracks,eleven supported0.30/0.10 mm outer
microvias and seven offset0.50/0.30 mm In2/In3 buried mechanical vias.
Keep the rejected310-item CC1 signal geometry unchanged;56 power-restoration
items complete the old supplies. Total new conductor121.89025100660548 mm,
including97.83351775251693 mm CC1 signal. No original Cu retires or changes.

Nineteen actual original pad/Cu contacts and four original/current individual
filled-polygon contacts are frozen. Each filled contact identifies a retained
original connected-Cu witness; no zone-label anchor is accepted. All source/
new Cu and physical hole checks pass in RAM under the explicit0372 count
ceilings. Existing disjoint supported-span/adjacent outer-stack rules are
unchanged; no unsupported historical-hole or mixed-drill exception is added.

Require exact104 native finding payloads,every raw original Cu/nonconductor
declaration/profile,independent stable three-fill replays,inverse byte-exact
13-open parent/all201 groups/nine empty integer filled-zone XORs,fault and
physical drill controls,portable source/canonical pin checks and native
visual review before separate selection. All Type-C/ESD/attach/partial-power,
power capacity/load-sharing/return,electrical/current/thermal,controlled-stack,
process,fit and independent Gate A holds remain. No hardware or fabrication
release is authorized; zero opens remains unfinished.
