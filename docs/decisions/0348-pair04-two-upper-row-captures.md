<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0348: Bridge the row escape with two supported upper captures

Date: 2026-12-02
Status: Accepted for bounded RAM restoration only.

The alternative-port one-capture search exhausts57078 coarse states and
hits100000 fine states. Native source F copper review shows the old row
through-hole inside a front-trace cavity, while original MODE_BOOT_N and
LED_SOUT Cu also block direct In1 entry. Both candidate endpoints remain
individually clear. No original control trace is retired or moved.

Freeze mechanical/review/pair04-front-dual-row-discovery-plan.json SHA-256
`cfd1fa7633d4ee27be54a3e9a98c9e8fa804efe3661f15584f37b3c1aa3e57c0`. Keep all109 original
retirements/19046 retained Cu and all previous source identities/poses/
selector cohort/junctions. Permit exactly two additional ROW03 F/In1
0.30/0.10 captures instead of one. The first at86.3,9.6 is already natively
clear, with source-hole clearance. Probe a return capture at83.8,8.9 and
ordinary In1/F leads, or search the existing bounds with a single In1-to-F
return. The return must pass every source/new/mutual hole and Cu guard.
Count the first capture as an actual indexed new hole before searching.

The outer-microvia cap increases only from eight to nine; one separately
offset mechanical In2/In3 selector via remains. No new centre microvia or
aligned mechanical exception. Use ordinary0.20 mm Cu/clearance and existing
25 mm/node/step bounds, preserving both original row ports. Return to the
actual F through-hole at81.25,10.15. Every15-open/full204-group/retained-
source/exact104/replay/inverse/fault/source/visual gate remains unchanged.
No current/default-off/package/pin/profile/rule change, PCB write, source
selection or fabrication release is permitted.
