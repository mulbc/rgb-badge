<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Fixed reset and latch discovery, 2026-12-04

The selected board remains the qualified12-open CC1 continuation. Eight
bounded ordinary-width reset/latch searches and three finer local access
screens establish no complete successor. They retain all200 original pad
groups/all19653 attached source Cu and leave12 matching opens. None writes
a PCB,adopts a narrow rule or counts a partial access as progress.
The frozen record is mechanical/review/fixed-reset-latch-discovery-12.json;
tools/check-fixed-routing-discovery.py checks the exact source and outcomes.

Reset ESP_EN joins a four-pad existing group to isolated U51.3 only in the
schematic. B/In4 forward,full six-layer forward/reverse and B/F through
forward attempts each reach600001 states without a join. Full-stack
forward/reverse attempts at2000000 states also reach their bounds. These
are finite failures,not proofs that no physical route exists. The exact
SN74LVC1G11DRYR and ESP32-S3-WROOM-1U-N16R8 manufacturer pin/package
references are recorded in ADR0377; all logic,RC/protection/current and
boot/default-off behavior stay fixed.

LED_LAT's forward graph exhausts299 states near U1.27; reverse reaches
600001. A0.005 mm ordinary-width B.Cu access graph exhausts7038 points
without a copper-clear supported capture. Rechecking permitted supported
hole-span projections makes no difference:there is no copper-clear
candidate before drilling is considered. The separate local0.12 mm
comparison exhausts12432 points with no clear capture. No narrow rule
is adopted and no partial geometry is accepted. These local screens cover
a superset of the courtyard-constrained candidate space; their failures
do not establish feasibility for any narrower subset or arbitrary geometry.

At the actual LAT pad centre,the ordinary0.30/0.10 mm B/In4 capture clears
B.Cu but retained COL_05_B In4 track b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee
crosses it. ADR0383 therefore authorizes a separate coupled RAM study:
explicitly replace only that named original0.20 mm segment,keep all other
19652 attached source Cu/all200 original pad groups,and restore the
column around the new ordinary capture before completing LAT. This one
intentional retirement must be frozen and reversed exactly; it is outside
the unchanged-source failure snapshot above. A temporary column split or
new ground/power split is rejected,even if a new LAT route exists.

The first coupled search reaches its column bound. It finds a LAT path
but refilling separates the original PAIR03 ground from its old ground
group,so that path is rejected too. Neither result changes the selected
board. The reverse column proposal also finds a route,but has the same ground
split. A finer ordinary column access succeeds at84.280,7.750 mm. With
LAT routed first,the new ground repair uses three ordinary B tracks,
0.7610231018619373 mm,to restore all197 ground pads. The column remains
split1+16 despite a matching total12 opens. This intermediate is rejected;
equal open counts cannot hide loss of an old source group.

The exact142-addition/one-retirement recipe is frozen in
mechanical/review/column-latch-partial-ground-plan.json as explicitly
unselected/incomplete. tools/check-column-latch-partial-plan.py pins it;
tools/check-column-latch-partial-routing.py rebuilds it in RAM through
three refills and proves the actual old-column split,restored ground/LAT
and zero orphans without writing a PCB. It is a negative control,not
an acceptance gate for a new board.

Column through-hole,farther-target and front-preferred searches continue
under the same source/clearance/profile/complete-original-group constraints.
An independent VBUS sense-branch study is authorized in ADR0386; it cannot
be combined with the incomplete column recipe without new source proof.

Commit7dba9c80dd63298d30e3dfe89309e8d572bb3fb4 passes
[hosted validation47382483556](https://github.com/mulbc/rgb-badge/actions/runs/47382483556),
verified against its exact head. The selected board remains12-open SHA
6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.

All electrical/timing/edge/return,thermal/current,controlled-stack/process/
fit,541 historical centre-via and independent Gate A holds remain. Native
qualification and separate selection are mandatory for any successor;
zero opens remains unfinished and fabrication remains prohibited.
