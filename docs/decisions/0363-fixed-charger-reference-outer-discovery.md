<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0363: Fixed charger-reference outer-layer discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

On selected14-open source d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709,
CHARGER_EN2 has isolated U38.1 and the original R88.2/U41.5 two-pad group.
Recent row-cell retirements change B corridors relative to ADR0140's source.
Recheck only this exact net, retaining all19161 source Cu,483 fixed parts,
202 pad groups, profiles and rules. No threshold or shunt-load change.

Re-rendered TI LM4040 SLOS456Q pages4/54 from cached PDF SHA
f43b6b6d3ecd51c8c90b70a7c4630c7e3140822b0073953ed2459df81b251c1c.
DBZ pin1 is cathode,pin2 anode,pin3 may connect to anode. Existing lands
are the rotated manufacturer1.3×0.6 mm pattern with2.1/0.95 mm spacings.
Keep exact LM4040A25IDBZT, local pin numbering and both ground contacts.

Probe ordinary0.20 mm B/In4 routes and only supported0.30/0.10 mm
microvias,0.025 mm grid,80 mm endpoint radius and400000 expanded states
per direction, weighted nearest-goal heuristic2. Use the existing board
search rectangle0.7–113.3/0.7–31.8 mm, at most120 mm conductor/12 vias.
Exact native source/own-pad/new mutual Cu and every source/new hole rule
remain unchanged; no unsupported old-hole/same-span aligned exception.

No PCB, source retirement, part move, pin/net/profile/zone/rule/current/
protection/NTC/timer/default-off change. RAM acceptance requires the full
three-pad charger-reference group,all202 original groups/all19161 attached
original Cu,GND197/VLED42/USB33,gauge source2,13 matching opens and zero
orphans. A separate full plan and native104/replay/inverse/fault/source/
visual gates precede selection. Analog noise,shunt load/transient,current,
thermal,part,stack/process/fit and independent Gate A holds remain.
