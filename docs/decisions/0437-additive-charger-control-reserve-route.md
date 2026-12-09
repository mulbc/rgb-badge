<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0437: Prepare an additive charger-control alternative around the clock cell

Date: 2026-12-08
Status: Accepted for ignored additive RAM study only; no original retirement.

The existing CHARGER_EN2 B loop is one obstruction around the three driver
clock pads. Prepare a concrete additive alternative before considering any
separate source-leaf replacement. Start independently from the selected
nine-open heartbeat source;do not combine the column-retirement study.
All20245 original Cu,197 original pad groups,483 parts/pads/poses/fields,
profiles and original APP/GND faces remain unchanged/preserved. No original
CHARGER_EN2 or APP item is retired or moved in this study.

Rechecked TI BQ24074 SLUS810N Table7-1/pin figure and appended RGT0016C
land4222419/E07/2025. Official PDF https://www.ti.com/lit/ds/symlink/bq24074.pdf
cached ignored as bq24074-2026-12-08.pdf,SHA
4fe4e4f9855501f83b400c6932e3098439e51c50539e40dc45b44a8d509e8db1.
The older pin-view B caption/current C appendix distinction is already
recorded in power-replacement-library-audit.md;the supplied-package Gate A
hold remains. EN2 is pin5;no mode/current-setting change is authorized.
Rechecked cached LM4040 SLOS456Q DBZ pin1/cathode and DBZ0003A land.
Exact LM4040A25IDBZT,BQ24074RGTR and ERJ2RKF1002X remain fixed.

Route ordinary0.20 B Cu between actual U38.1 centre(80.95,3.275) and the real
retained CHARGER_EN2 segment ab7c21f7-432a-49a0-b5a4-1637ffc6511c at
(87.50,10.30) mm. The latter point lies on its87.05,9.85→88.15,10.95 line.
No dummy terminal or pad is created. Exclude new-route centres from the
clock-cell rectangle X81.7–87.1/Y3.9–12.5,expanded conservatively by the
0.10 track radius. This prevents merely duplicating the old obstructing
path. Keep0.20 actual foreign clearance,full foreign via captures,unchanged
edge rule;no new hole. Bound20 mm conductor,0.025 samples,X77–91/Y1–14,
max500000 states. This is an alternate same-net physical path,not a new
logical join or open-count reduction. No source/current/protection/default-off
setting or firmware changes. Electrical coupling/return remains unqualified.

Require all197 original groups/all20245 attached Cu,original faces,zero
orphans and9 matching native/physical opens. Before any candidate PCB,
freeze exact new geometry and finite real-port contacts;require exact104,
three stable refills,replays/inverse/fault/source/visual and separate review.
This additive study does not authorize removing the old loop or selecting
a clock successor. All541 historical centre-via,controlled-stack/process/
fit/electrical/thermal and independent Gate A holds remain;no fabrication.

The B-only graph exhausts14472 states without a reserve path. Compare the
supported six-layer graph from actual U38.1 only to actual retained segment
ab7c21f7-432a-49a0-b5a4-1637ffc6511c only,even though both already share an
original net group. The goal is a distinct physical parallel path,not a
connection-count reduction. Exclude all new B/In4/In3 Cu and designed via
captures from the same clock-cell rectangle;F/In1/In2 may cross it. Permit
at most sixteen supported0.30/0.10 outer accesses/four offset0.50/0.30 cores,
no through/centre via,20 mm total new Cu,0.050 samples/weight24/2000000
states per direction,with F preference. Require an actual nonempty new-path
component independently joining the two finite ports;old copper cannot be
used to claim that new component complete. All original/source/9-open,
physical/exact104 and qualification requirements remain unchanged.

The three-lower-layer reserved graph exhausts10159 states. Compare reserving
the same rectangle on B only;allow supported inner-layer travel beneath it.
This does not establish usable future clock captures:those must be checked
against the actual new inner-layer route before any separate replacement
proposal. Keep all original Cu/197 groups,real ports,20 mm/16 outer/four
core/no-through,full geometry/hole and9-open/exact104 requirements. No old
loop removal or clock selection is authorized by this comparison.

The B-only-reserved six-layer0.050 graph also exhausts10159 states.
Compare the same fixed-source/sink input at0.025 samples,keeping all
original Cu,20 mm/16 outer/four core and the complete physical/source/
qualification requirements. This changes sampling only;no original
charger-control loop retirement is authorized.

The0.025 B-reserved refinement exhausts39902 states without a bypass.
Rollback remains9 opens with every source group/Cu,original faces and
zero orphans. No PCB or original charger-control retirement results.
