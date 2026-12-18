<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0351: Restore the selector from a controller-reachable lower capture

Date: 2026-12-03
Status: Accepted for bounded RAM-only restoration.

The surface selector escape succeeds in1301 coarse states (6.610660 mm),
and its In1 continuation reaches the eastern cohort in199 states (10.302082
mm). The remaining B route exhausts147 coarse/560 fine states: this cohort
lies in a different B routing cavity from the actual controller junction.
Keep the partial result unselected; a filled endpoint cohort is not a join.

Freeze mechanical/review/pair04-front-lower-selector-discovery-plan.json
SHA-256 `85e8d019749daa2fe371f67c63cc3ac1cccf04d43fed6d0dfa0972497e9314dd`. Keep all109
original retirements/19046 retained Cu, three exact poses and72 successful
new Cu. Remove only three proposed new items: the unused aligned lower
In3/In4/B pair at98.15,10.9 and its In3 link to the fixed mechanical core.
No original conductor or hole is additionally retired or moved.

Refill this partial state and preserve every original non-selector group
and retained attached Cu before further work. From actual B controller
junction98.2,8.75, screen ordinary B fan-out at most4 mm to a supported
aligned In3/In4/B0.30/0.10 pair, within x97–103/y6.5–12.5, steps0.05/0.025,
100000 states. Restore In3 from the existing core98.15,11.4 to a legal pair.
Keep the total selector conductor at most25 mm, nine outer microvias/one
fixed offset mechanical core, all source/mutual Cu/hole/span restrictions.

Reject positive-length collinear overlap with retained source selector Cu.
A candidate capture must either cover the actual original junction or
remain off retained B selector Cu; do not create a redundant loop or cover
an old dangling end by an overlapping dummy lead. Verify the actual old
junction and complete preserved backbone, all204 original groups/19046
retained Cu/15 matching opens/GND197/VLED42/USB32/row18/selector3/gate4/no
orphans and all later exact104/replay/inverse/fault/source/visual gates.
No PCB write, source selection or fabrication release is permitted.
