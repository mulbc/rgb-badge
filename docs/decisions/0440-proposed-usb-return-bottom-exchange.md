<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0440: Lift only the proposed USB supply jumper to the bottom layer

Date: 2026-12-09
Status: Accepted for ignored RAM comparison;no selected successor.

The294-item clear/GND/USB input from ADR0435 restores USB33 and Ground197
but cuts the original protected-battery group5 into2+3. Repeated battery
return searches fail. Instead change only the proposed USB supply jumper.
This is +3V3_USB supply copper,not either USB differential data net.

Starting from frozen input SHA
3f821939b488e1b813f4ef3698d90fe3132ff6f246442b75e2a02777dd1d503f,
replace only its six proposed In4 tracks between(72.25,31.05) and
(76.20,31.20) with same-coordinate ordinary0.20 mm B tracks. The proposed
UUIDs are6b6a54c4-cf50-4f33-b6ea-895d1ffa8185,
9016fc77-88ca-46d4-b4a4-9df250f0fb54,8928ed30-5f17-41f9-82b1-26f74c4ef320,
788f3267-441c-4628-8342-4c7eea026e33,18e4ff99-071a-4753-b59c-2732a0c5efd9,
5975c404-57d1-4fc2-8b5f-d0dc016922b4. None is original source Cu.
Add supported0.30/0.10 B/In4 captures at the existing supported In3/In4
proposed endpoints. Their adjacent same-net alignment must pass the actual
supported-span audit;no mechanical/legacy projection exception is introduced.
No new core,through or centre via. Maximum296 additions,32 new vias;
USB itself remains within20 mm/four outer accesses and zero core.
Keep full0.20 foreign clearance,0.25 physical hole spacing and original
edge rule. All original20245 Cu,197 live pad groups,483 exact parts/pads/
poses/fields,profiles and APP/GND layer faces remain fixed. No original
APP or other conductor retires. No component move,setting,current limit,
protection,default-off,firmware or stack change is authorized.

Require all197 original groups/all20245 attached original Cu,zero orphans,
complete old battery5/USB33/Ground197/VLED42/APP47 and eight matching
native/physical opens over three refills. Reject any new original split.
Freeze complete exact proposed-only replacement/addition/contact geometry
before any PCB,then require exact104,replay/inverse/fault/source/visual and
separate selection gates. Current capacity,voltage drop/return/noise,
electrical/thermal/process/fit/stack,541 historical centre-via and independent
Gate A remain unqualified;fabrication is prohibited.

The first same-coordinate B lift conflicts with retained DISPLAY_ENABLE
track d2b348c5-c5c9-5025-b237-2f29d2c61017 near the right proposed capture.
Keep that original control trace. Replace only the proposed right access
and its five proposed In3 leads with a supported aligned In3/In4/B pair
at(76.15,30.80),reached by an ordinary In3 lead from the same real frozen
contact(76.151904,30.849096). Compare ordinary B paths from the unchanged
left proposed capture(72.25,31.05),X71.5–76.8/Y29.5–31.8,0.025 samples,
max100000 states. The same32-via/four-USB-outer/no-new-core/20 mm USB
bounds apply;allow at most310 additions to accommodate bends. Full capture,
actual-hole,edge/original-group/8-open and later qualification gates remain.
This changes proposed items only;no original DISPLAY_ENABLE or other Cu
retires. Freeze a real route,not a collision-suppressing contained stub.

The revised right capture conflicts with retained ROW_14_A B track
1dd2bbc4-8d26-5820-90c4-94f089f6b27f. Keep it. Screen right aligned captures
in X75–76.8/Y29–31.2 at0.025 samples,using at most2.5 mm ordinary In3 lead
from the same real frozen USB contact. Screen full captures/actual holes
before B routing,and compare at most32 geometry-clear inputs. Retain the
same B routing window,20 mm USB/four outer/no core,total310-addition limit
and every original/source/native/qualification gate. Omit any proposed
lead wholly contained in its own new capture rather than counting it as
an essential connection. No original row/control/power item changes.

The bounded right-offset screen finds zero full-capture-clear paired
In3/In4/B access poses. No B route or eight-open candidate results. Keep
all original row/control copper and retain the unchanged selected source.
