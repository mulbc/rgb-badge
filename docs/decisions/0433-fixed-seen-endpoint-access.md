<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0433: Compare fixed heartbeat-seen endpoint accesses

Date: 2026-12-08
Status: Accepted for bounded ignored RAM geometry only; unselected.

The fixed LED-clock pads have no direct supported lower access in the bounded
fine screen;all48 nonzero tiny U1 translations conflict with existing foreign
Cu,the unchanged pose has no clear clock capture. Keep these negatives and
continue independently from the selected nine-open heartbeat board with
HEARTBEAT_SEEN. Exact SN74LVC1G74RSER RSE-specific page4 drawing in cached
sn74lvc1g74-2026-11-12.pdf SHA e46a5a867fec742290000dca5ed3b291535f3c4418ef2ae267acc4ab51b26d8a
maps U49.3 Q/U50.6 D;the generic package table is not the RSE pin map.
All exact part/pad/pose/profile fields remain fixed.

Compare two actual-pad lower/offset-core/upper endpoint chains. Each uses
four supported0.30/0.10 outer accesses,one offset0.50/0.30 In2/In3 core and
two ordinary0.20 tracks,with finite original-pad contact through the actual
B/In4 microvia. Source trial lower centre(10.95,1.50),core(10.60,1.85),upper
(10.25,2.20);target(112.80,24.75),(112.45,25.10),(112.10,25.45) mm.
No dummy pad/overlap lead or original retirement. Compare with and without
the frozen19-item protected-battery return from the32-item clear-access
recipe only if all new captures/actual holes are clear. Any supply split
is explicitly rejected until restored;no partial selection.

Require0.20 width/clearance,full designed annuli,actual physical spans/0.25
hole floor,all197 original groups/all20245 attached Cu,483 fixed parts/
profiles/faces and zero orphans before using an endpoint input. No original
Cu,part,pose,current/protection/default-off change. A complete future join
requires8 native/physical opens,total signal180 mm,at most ten additional
outer/six core bridge accesses,exact104,replay/inverse/fault/source/visual
and separate selection. All541 historical centre-via and electrical/timing/
thermal/process/stack/fit/independent Gate A holds remain;no fabrication.

The first target core at(112.45,25.10) conflicts with the full designed
capture of original GND centre microvia f7dcd645-33de-5cab-b58b-40e3eba9a605
at(112.00,24.90),so both recipes are rejected before refill. Compare eight
core offsets around the fixed actual target lower contact (diagonal plus/
minus0.35 mm or axial0.50 mm),and eight analogous upper offsets around each
core (64 target access poses). Require unchanged0.50 copper-edge clearance
for every designed capture,all original/new full captures/holes and source
group/Cu gates before accepting any endpoint input. No original via change.

The second core clears the original ground capture but the target lower
microvia at(112.80,24.75) conflicts with original DISPLAY_CLEAR_OK In4 track
9798c0b0-4923-5e2a-a46b-7251c61a35fb. Keep that original track. Compare an
actual-pad-overlapping lower contact at(113.00,24.75),offset core
(113.15,25.25) and upper(112.80,25.60),plus screened core/upper offsets within
1 mm of that real lower contact in0.050 mm steps. Every designed capture
must obey the unchanged0.50 mm edge floor;all original/full-geometry/source
gates remain. This changes only proposed endpoint access coordinates.

The third14-item endpoint geometry passes all designed captures/holes but
cuts the same protected-battery four pads/twenty original Cu in three10-open
fills. Adding the exact19-item return restores every original197 group/Cu,
all original faces and zero orphans in three9-open fills. Freeze this33-item
ignored input SHA f9cd5e6ea9a6dd98747346d4e8b770e73a8082963d1538827bfe465fb0665b39.
Compare the complete HEARTBEAT_SEEN bridge on F/In1/In2/In3 with In2 or F
preference,0.050 samples/weight24,max2000000 states per direction. Outer
transition cost80/core320 is only a search preference;ten new bridge outer/
six core and180 mm total signal ceilings remain (combined25 outer/ten core).
No old Cu/part/profile/current/safety or qualification gate is changed.

The public33-item source-preserving recipe is frozen as
`mechanical/review/seen-front-access-plan.json`,SHA
1eabe1c427263623f1919e8f9b93de4c237a3bb3c97f59d827cdfca95e29c1c2.
The native guard independently checks all197 groups/20245 original Cu,483
fixed parts/pads/fields,19 full captures/actual holes/faces,actual finite
U50.6/U49.3 contacts and three9-open fills. Checkpoint SHA
c9f3813c34d481eb7c3943ad68034e449001d7cb2f5d3cbe6b0e5a120200801d. This is incomplete access only,no signal
join or selected successor. SourcePCB/profiles remain unchanged.
