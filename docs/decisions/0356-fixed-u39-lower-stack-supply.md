<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0356: Fixed U39 lower outer-stack supply discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM discovery only.

ADR0355 exhausts11230 states and21748 exact capture candidates, with24
clear B/In4 accesses but no main supply join. Source In3 contains the
original +3V3_USB plane52361cb6-e447-5a7a-8fab-433f1b57c9c9.

Permit only an aligned pair of0.30/0.10 mm B/In4 and In4/In3 outer
microvias at each candidate access. Test both against all source Cu/pads
and holes and the pair against each other, under the existing supported
same-net adjacent outer-stack rule. Keep all other0355 bounds, all original
Cu/parts, ordinary0.20 mm supply width and no centre transition. The B
approach remains exact native-screened; no part, original Cu or rule changes.

A plane entry must contact an actual original filled polygon containing an
original independently main-connected supply witness, and retain that
contact after refill. Mere zone/net membership is insufficient. RAM refill
must preserve all203 prior groups/all19124 original attached Cu,USB33,
GND197/VLED42,14 native/physical opens and zero orphans before separately
frozen PCB qualification. No PCB or fabrication release is authorized.
All sensor/bypass/thermal/current/protection/process/fit/Gate A holds remain.
