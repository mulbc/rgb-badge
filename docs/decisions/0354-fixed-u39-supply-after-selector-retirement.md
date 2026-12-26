<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0354: Recheck fixed U39 supply after the former selector wall retires

Date: 2026-12-03
Status: Accepted for bounded additive RAM discovery only.

Use selected15-open source SHA
fc72f7fa113a17587079bb4246e469127f5deba2f77c2e63c0662c7f3e4a2694.
All row-gate groups are closed. U39.5 remains isolated from the32-pad main
+3V3_USB group. ADR0254/0255's fixed-sensor searches used the23-open board;
its blocking B ROW_SEL_08 item db361ff2-8ade-5ab0-bd15-6c1bbad753f9
has since retired in the qualified PAIR09 private branch. It is absent from
the selected source. This is a changed source corridor, not repetition or
permission to omit any further original Cu.

Rechecked TI TMP390 SBOS904A pin page3 and DRL0006A package/land pages24/25
from ignored cached PDF SHA49bba45b91c8e4671d75692696c183eebd4f075ee674be362d84286b41389a95.
Pin5 is VDD; local lands retain0.67×0.30 mm pads,0.5 mm pitch and1.48 mm
row separation. Exact TMP390A2DRLR U39 and every part/pose/pad/field/net
stay fixed. Keep C50's U39 association and original3.816022 mm VDD-pad
distance; C51 remains U40's capacitor. The manufacturer's close bypass and
programming guidance remains an unresolved qualification requirement.

Probe ordinary0.20 mm B supply templates from actual U39.5 at56.885,15.5
to main-group B Cu, starting with the C50.1 endpoint57.285,19.295. If needed
search x52–60/y13–20,0.025 mm eight-neighbour steps,100000 states and12 mm
maximum conductor, with exact original/main-group witnesses and full native
edge/merged-segment clearance. No new via, original Cu retirement, part move,
threshold/current/protection/NTC/timer/default-off/profile/rule change or PCB.

A complete candidate must preserve every203 prior group and all19124
attached original Cu, main GND197/VLED42 and complete USB33, all sensor
programming/output groups,14 matching opens and zero orphans. Separately
freeze the full plan before ignored PCB/exact104/replay/inverse/fault/source/
visual qualification. All thermal/bypass/return/current/part/process/fit/Gate A
holds remain; no hardware performance or fabrication release is inferred.
