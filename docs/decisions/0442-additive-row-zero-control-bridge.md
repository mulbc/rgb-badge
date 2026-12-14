<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0442: Prepare an additive row-zero control bridge on existing vias

Date: 2026-12-09
Status: Accepted for ignored additive RAM only;no original retirement.

Conditional column-main access screens identify original ROW_SEL_00 In2
track987a9505-c355-5306-a183-4fa4d5ec0b07 as the single obstruction for a
supported target gateway at core(76.575,10.00),upper(76.925,9.65). This
conditional inventory did not remove that track or qualify connectivity.
Prepare a concrete parallel path before any separate replacement decision.

From the unchanged nine-open source alone,join existing ROW_SEL_00 In1/In2
vias5d3aaf69-1bc8-5939-b073-655a6af272f7 at(75.70,10.65) and
7d3b2ec8-5b97-52ea-8553-232a0bfded61 at(77.75,9.65),using ordinary0.20 In1
Cu with0.20 actual foreign clearance. First compare a dogleg through
(77.75,10.65),then a bounded0.025 In1 graph,X75–78.5/Y9–11.5,max100000
states,8 mm total. No new hole,part,pose,profile,current/protection/firmware
or default-off change. Keep all20245 original Cu/197 groups and483 parts.
Reserve the prospective foreign COL_05_B upper0.30 capture at(76.925,9.65)
with full physical0.20 clearance;this reservation authorizes no column
retirement or source-geometry omission in the additive study.

ROW_SEL_00 is U2 Q0 output pin11,not an address input;it drives Q17's gate
through PAIR01.2 and retains R22.1's exact100k pulldown. Nexperia's readable
Rev6.1 pin table confirms Q0=11,with all outputs low when E is high. Its
PDF byte download returns403;the owner was asked for a local reference
copy and no retrieval workaround is attempted. Exact74HC4514PW,118 and
its unchanged SOT355-1 package remain subject to the recorded visual/Gate A
hold. Diodes2N7002K-7 DS30896 Rev20-2 is rechecked and cached exactSHA
669e5d68d6458e0879d7396416bdcdb3ef9966ea60f054773d4c891d735aa818.
The unchanged three physical ROW_SEL_00 terminals,gate/default-off topology
and all row timing/noise/3.3V drive qualification remain mandatory.

Require full source/part/APP/GND-face preservation,zero orphans and nine
matching opens across three native refills. Prove finite contacts to both
retained vias and a continuous new-only path independently of old copper;
no contained stub or dummy terminal. Freeze any exact path before a PCB;
require exact104,replay/inverse/fault/source/visual and separate review.
A later retirement of the original horizontal row-control track requires
its own explicit scoped decision and complete source-group/Cu proof.
All electrical/process/fit/stack/541 historical centre-via/Gate A holds
remain;this additive bridge alone closes no open connection.

The first In1-only bridge graph exhausts3118 states. Expand only the local
window to X73.5–79/Y7.5–13 at the same0.025/100000-state/8 mm bounds.
Keep every source item,the exact retained via contacts and prospective
column capture reservation. No original row-control retirement is authorized.

Also compare an ordinary In2-only bridge between the same actual retained
via centres in the expanded window. Reserve both prospective COL_05_B
core0.50 capture at(76.575,10.00) and upper0.30 capture at(76.925,9.65),
with full0.20 clearance. Keep8 mm/no-new-hole/all-original preservation
and every native/qualification gate. This still retires no original track.

The expanded In1-only and In2-only graphs exhaust4082 and2203 states.
Compare the combined In1/In2 graph with at most two new supported0.30/0.10
In1/In2 microvias,still8 mm/max100000 states/0.025 and the same local window.
Use actual existing same-net vias without duplicating their holes;new
captures must clear every full foreign annulus and the prospective column
captures,with actual0.25 hole spacing and supported-span rules. Keep all
original Cu/197 groups/483 parts/profiles/default-off topology and every
native/exact104/qualification gate. This changes proposed access only;
no original row-control or APP retirement is authorized.

The combined graph finds26 items,3.188478 mm and one supported upper via.
Exact visibility simplification reduces this to seven items:six ordinary
tracks/one microvia,2.9935122827696614 mm. Frozen active plan SHA
b2f2fcc51e90b7a4717a3405869eb1a483efb135ee322c7f3584488f3d126d81.
Three native refills preserve all197 original groups/20245 source Cu/483
parts and all three row terminals at9 opens. Full captures/holes,real old
via contacts,new-only continuity and unchanged APP/GND faces pass. Five
single-item new-only faults disconnect;two short corner omissions remain
masked by neighboring endcap overlap and are recorded explicitly,with two
paired controls. The essential new layer-transition omission disconnects.
No claim that all seven single-item omissions disconnect is made.

Ignored prototype SHA345e5673c241797b080bc2c2ad85cfd3b4913950c1c2edf85b45d34bed197989
has exact104 inherited findings,three stable hashes,two independent
three-fill byte-identical replays,and three byte-exact inverse source
reconstructions/nine empty integer zone XORs. Native In1/In2 before/after
panels were visually inspected with physical holes and prospective column
capture reservations marked. All original Cu,including the obstructing
horizontal row track,is retained. This qualified additive alternative is
still9 opens and is not selected;the local manufacturer-byte request and
all electrical/package/process/Gate A holds remain.
