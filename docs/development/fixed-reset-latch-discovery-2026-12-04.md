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
board. Reverse coupled discovery continues under the exact same source,
clearance,profile,part and complete-original-group constraints.

All electrical/timing/edge/return,thermal/current,controlled-stack/process/
fit,541 historical centre-via and independent Gate A holds remain. Native
qualification and separate selection are mandatory for any successor;
zero opens remains unfinished and fabrication remains prohibited.
