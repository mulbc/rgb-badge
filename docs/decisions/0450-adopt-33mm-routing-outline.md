<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0450 Adopt the 33 mm working routing outline

Date: 2026-12-14

The owner confirmed that the enclosure will be designed around the finished
PCB. Use the 114 × 33 mm board as the working routing source once the saved
board and its inverse pass verification. The change extends the lower long
edge by 0.50 mm. The USB-end edge, components, existing copper and electrical
settings retain their current coordinates and values.

The 35 mm outer width target leaves 2.00 mm total for case walls, PCB
assembly clearance, fabrication tolerance and any rail intrusion. The older
1.00 mm-per-wall trial uses that whole budget even before clearance.
Design the internal board seat, retention and USB opening together with the
enclosure. Verify the connector's 0.80 mm board recommendation against the
1.00 mm routing study and the final stack. Physical fit and independent Gate A
remain pending.

Replay the [clear routing study](../../mechanical/review/wider-clear-routing-study.json)
with the unchanged project profile. Selection requires eight matching opens,
all 197 original groups, all 20,245 original conductors, zero orphans and the
exact inherited DRC ledger. Verify that removing the added copper and
restoring the lower edge reproduces the previous outline, copper and filled
zone geometry.

For the next heartbeat comparison, combine its verified signal endpoint
accesses with the 33 mm clear candidate. Reuse any identical shared copper
once. Require both accesses to coexist through refill before searching.
Preserve the clear join, the ground return and every accepted group and
conductor. Continue the surface routing comparison with the measured
lower-edge supply window reserved.

## Selection evidence

The [saved KiCad checkpoint](../../hardware/coupon/rev-a/staging/led-clear-routing-trial-114x33mm.kicad_pcb)
has SHA-256 `22ec8ed3ee3b561004e74fede056320e6e0949e80e056a6fa8d67ddb4ff58b88`.
Three native refills preserve the full original ledger, with 20,465
attached copper items, zero orphans and eight matching opens. The full
DRC ledger matches all 104 inherited findings. Three inverse refills
restore every original zone polygon and reproduce the prior source bytes
after restoring its copper order. The rear plot was inspected at the
extended edge and the ground return.

Repeat the selection checks with `tools/check-clear-33mm-routing.py`
using KiCad's Python interpreter.

## First heartbeat bridge

The reserved-window forward search finds a heartbeat path in 1,446,556
states. The bridge adds 165.45 mm in 151 tracks, eight outer microvias
and two offset cores. Refill disconnects R105.2, R2.2 and R3.2 from the
original ground group. Rollback recovers the eight-open input.

Compare additive ground returns on this rejected heartbeat input using
ordinary 0.20 mm tracks and up to four supported B/In4 microvias total.
Limit the return to 15 mm total and use only real copper or witnessed
filled polygons in the isolated and main ground groups. Keep the selected
clear path and its ground return fixed. A successor requires seven
matching opens with all eight-open groups and copper preserved, zero
orphans and the same DRC ledger.
