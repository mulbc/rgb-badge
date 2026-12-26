<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0436: Recheck the authorized coupled column/LAT recipe from nine opens

Date: 2026-12-08
Status: Accepted for bounded ignored RAM only; unselected.

ADRs0383–0385 already authorize exactly one original COL_05_B segment
replacement to access U1.27,with complete column/LAT/ground restoration
before any successor. Resume that specific scope from the selected nine-open
heartbeat source,not the obsolete12-open source. Frozen partial recipe
`mechanical/review/column-latch-partial-ground-plan.json`,SHA
fb79e63583ce1abda0679100dad4fa40c2bb29f9129f6194d74fb7a36d9293e3,
has142 additions:136 LAT,three GND and three column-access items. It restores
LAT/ground but leaves original column17 split1+16;it is not progress.

The only named original replacement remains In4 COL_05_B segment
b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee,84.750,8.900→77.950,8.900 mm,
ordinary0.20 width. This explicit existing0383 exception supersedes the
recent default no-retirement constraint for this item alone. Preserve all
other20244 original attached Cu,their signatures/types and same original
pad groups,all197 original live pad groups,483 fixed parts/pads/poses/fields,
profiles and original APP/GND faces. No original APP item is retired or
reused as a waiver. Rechecked exact RTQ0056E land drawing printed page28
and pin page3 in the unchanged TLC59581 PDF SHA
c7a736e612dc1ff55057c1c4aa0409e26d401881e6ddb1c65f57fe4b8bfe2cfc.
Exact TLC59581RTQT/ESP32 parts and all electrical/package holds remain.

First reconstruct the partial in RAM and check every current source/new
interaction,all designed captures/actual holes/source groups. Any new
conflict or unintended source split rejects that input;no source PCB write.
Then compare only the missing column detour on supported six-layer geometry,
0.050 and0.025 samples,weight24,max2000000 states per direction. Target real
retained column Cu or actual source-witnessed current polygons;no dummy
anchor. Original0383–0385 ordinary0.20/clearance0.20/hole0.25/edge0.50,
column30 mm,LAT180,total220 mm and twenty outer/eight core ceilings remain.
The prior bounded option of two0.50/0.30 full F/B through vias remains a
separate column-only comparison,screened on every physical layer/hole and
0.751 mm board inset. No LAT through hole,new centre microvia or other
original retirement is permitted. Full designed captures are mandatory.

Require complete original column17 and LAT3,Ground197/VLED42/USB33/APP47,
all197 original groups/all20244 retained source Cu,zero orphans and8 matching
opens. Freeze any complete replacement/addition/contact recipe before a PCB,
then require exact104,stable replays,lossless inverse restoring the named
original segment,drill/fault/source/visual and separate selection gates.
All current/default-off/protection and electrical/timing/thermal/process/
stack/fit,541 historical centre-via and independent Gate A holds remain;
fabrication is prohibited.

The first source recheck rejects proposed LAT track
0ce671e5-3282-5cc2-9439-759d451d406f against current selected VBUS_CONNECTOR
track710ecac3-6ce1-5d89-93ff-3770fc733904. Keep that original VBUS track.
Replace only the proposal's33.60,8.15→33.00,8.75 B track with three ordinary
segments through(33.15,8.15) and(33.00,8.30). Freeze the144-item corrected
ignored recipe SHA01ec1d51a3312f543a8fa332f1b126c436cd0288f976d406623e15df82931353;recheck every capture,
hole and original group again. No additional original retirement or rule
change is permitted by this proposed-only local exchange.

The144-item recheck finds another proposed LAT In4 conflict with current
VBUS microvia00d033f1-f55b-5a96-9580-d3f28f69d263 at(39.30,7.25). Replace
only the proposal's In4 chain from(39.75,6.75) to(37.80,7.35) with an ordinary
local detour in X36.5–40.5/Y5.3–8.5 at0.025 mm samples,max100000 states.
Keep its real endpoint captures/tracks and all selected VBUS Cu fixed.
Screen full foreign captures and actual complete refill/source groups again.
Old12-open metadata is not evidence for the new source;new inputs must state
unqualified counters until independently refilled. No further original
replacement,part/profile change or rule relaxation is authorized.

The proposed B/In4 capture at(39.75,6.75) conflicts with selected ESP_EN
B track55acab16-978a-502c-b8db-6f71079639ac. Keep the reset trace. Expand
only the proposed LAT local exchange to the actual retained proposed B
endpoint(41.25,5.85),with a supported B/In4 capture there and an ordinary
In4 detour to(37.80,7.35),X36.5–42.5/Y5.3–8.5,0.025 samples. Retain all
source and qualification gates;no extra original retirement.

The first expanded In4 search has no path from the proposed(41.25,5.85)
access. Compare a B lead to(41.25,4.90),with a supported B/In4 capture there
and the same In4 target,expanding only the local Y window to4.5–8.5.
This is proposed-only geometry;all full capture/hole/source gates remain.

Both expanded proposed In4 local detours fail;the obsolete full LAT route
is not reused. Rebuild only seven access/ground items from the old recipe:
three column-access items,three ground tracks and the actual U1.27 LAT
B/In4 capture. Fresh ignored access recipe SHA4129712045099c62e99718c3da6fd5c5878113fe7f53997bbff0da0bc6c2aec6.
Independently recheck it,restore the column first under the existing30 mm
bounds,then discover a fresh full LAT route against the selected nine-open
Cu. Do not carry old twelve-open signal-route counters or presumed contacts
forward. Every source/retirement/geometry/qualification gate remains.

Fresh In2-preference and reverse front/full-span paths are rejected for
new ground/USB or USB-only splits,respectively. Compare a proposed column
front gateway from the actual fine In3 contact(84.28,7.75),via offset core
(84.63,7.40),to supported upper stack(84.98,7.05). Five new ordinary/support
items,ignored recipe SHA1c8622c05caaa8ca42c9d8d3e890d04a061ca13a7550dae44031cb34c29a95cc;recheck all
full captures/holes/source groups before any further routing. Original
single-item retirement scope and all bounds/gates remain unchanged.

The first front core conflicts with retained MODE_BOOT_N In3 track
c14ad5bc-a9d2-5f19-8cc6-f0e1edad35ad. Compare64 supported gateway poses:
eight core offsets around(84.28,7.75) (diagonal±0.35 or axial0.50 mm),and
eight analogous upper offsets around each core. Screen full captures,
actual holes and every retained source group;accept an input only after
three10-open refills with the authorized column split alone,original
faces and zero orphans. No original MODE_BOOT_N or APP Cu is changed.

All64 nearest gateway poses fail the full geometry/source input screen.
Compare a fresh column surface-backbone search that discovers supported
gateways along actual reachable source Cu rather than fixing nearest core
coordinates. F/B lateral travel;In1/In4 vertical only;In2/In3 access legs
at most2 mm actual Euclidean length,including finite endpoint leads.
Keep0.050/weight24/2000000 states,twenty outer/eight core and two column-only
full-span maxima,30 mm column and every original/input group/Cu/faces gate.
This changes search restrictions only;no new selected PCB or relaxed rule.

The2 mm surface-access graph exhausts1150 states without a column join.
Compare a5 mm actual plane-leg search ceiling to reach a supported gateway
farther along the source's real inner-layer component. Keep the same30 mm
column/20 outer/eight core/two full-span caps and all independent source/
physical/qualification gates. This relaxes only a search restriction,not
a copper,clearance,current or source-preservation acceptance requirement.
