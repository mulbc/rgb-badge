<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0400: Reserve an explicit ground return before replacing proposed signal Cu

Date: 2026-12-07
Status: Accepted for ignored RAM study only; unselected.

The proposed ESP_EN bottom bridge cuts the original filled connection from
PAIR03.1 to PAIR02.1. Removing only that proposed bridge restores all197 ground
pads, but upper-layer alternatives reach bounds or exhaust. Preserve a real
ordinary ground return before seeking a replacement, so its source-pad
connection becomes a native copper obstacle rather than a late fill failure.

First screen a0.025/0.050 mm ordinary0.20 mm B-layer ground path between the
actual fixed PAIR03.1 and PAIR02.1 pads, within the original source's individual
filled ground polygon and x74–82,y2.5–8.5 mm. Retain all original Cu/parts and
0.20 mm foreign spacing. The path must attach to both actual pads, be at most
12 mm and use no new hole. It is a real two-pad return branch, not a floating
stub or overlap added to hide a DRC finding. Do not save or select a PCB from
this preliminary screen.

Only if the return is clear, add it in ignored RAM while omitting the already
identified unselected ESP bridge. Compare supported signal replacements under
ADR0397; treat the explicit ground path as a real foreign-net copper obstacle.
Count its length within the existing additional30 mm bound. Preserve every
original199 group/all19845 attached Cu and exact483 parts, actual faces and
profiles. Require10 matching opens/exact104/zero orphans and separate frozen
contact/replay/inverse/fault/source/visual/selection gates before adoption.
No original retirement, rule/current/protection/default-off change or new
process assumption. All electrical/thermal/stack/fit/Gate A holds remain;
no hardware-operation or fabrication release claim follows.
