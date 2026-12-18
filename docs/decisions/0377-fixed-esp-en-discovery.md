<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0377: Discover a fixed-part reset qualification connection in RAM

Date: 2026-12-04
Status: Accepted for bounded ignored RAM study only; no PCB selection.

The selected12-open source is6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.
ESP_EN has a four-pad/20-Cu original group (U3.3,C5.1,R43.2,TP2.1)
and isolated U51.3 at97.925,1.750 mm on B.Cu. Connect the existing signal
to the existing AND input without changing logic,RC values,supervisor
reset,boot/default-off behavior,current limits or protection.

Rechecked exact TI SN74LVC1G11DRYR SCES487I pin page3 and DRY0006A outline/
land pages31–32 from ignored PDF SHA
ffd953703273b43844eae23cfbf31cfc801a3b9443f2c863d49dde62f5a9232b.
Pin3 is B input,pin4 Y; local0.5 mm pitch/0.6 mm rows and0.2 mm lands
remain exact. Rechecked exact ESP32-S3-WROOM-1U-N16R8 using Espressif
module datasheet v1.8 pin page11 and module land page46, SHA
27d71971da07c280c6068d08c74720d1a25b8f20cf8494dc1765bdd28d40d435.
Module EN is pin3,with existing1.5×0.9 mm outer lands/1.27 mm pitch;
all module geometry and antenna/thermal/reset-timing holds remain unchanged.
Manufacturer PDFs and rendered pages remain ignored/uncommitted.

Permit fixed-part ordinary0.20 mm routing/0.20 mm clearance on a0.025 mm
eight-neighbour graph,x25–109/y0.7–31.8 mm. Try B/In4 and then all physical
layers B/In4/In3/In2/In1/F,each at most600000 expanded states per direction.
Use only0.30/0.10 mm supported adjacent outer microvias and offset0.50/0.30
mm In2/In3 mechanical cores; no new centre microvia,through hole,aligned
mechanical stack,narrow escape or clearance waiver. Bound proposed signal
length180 mm,outer microvias16 and mechanical cores8. These are study
ceilings,not a qualified fabricator stack or signal-integrity approval.

Screen actual foreign source/new Cu and all physical holes,with unchanged
0.25 mm hole-edge floor and only previously supported disjoint projections/
same-net adjacent outer aligned stacks. Refill and require every200 source
pad group/every19653 attached source Cu,all483 unchanged parts/profiles,
GND197/VLED42/USB33/APP47 and complete separate CC1/CC2. Native and physical
counts must both reach11,ESP_EN5,zero orphans and no other lost connections.
A partial/rejected topology remains unselected; preserve its evidence.

Freeze the complete ledger before an ignored PCB. Exact104 native findings,
stable independent replays,inverse source/raw geometry proof,fault/source/
visual gates and separate selection remain necessary. Existing reset/boot/
partial-power/return/noise,current,thermal,process/fit/controlled-stack,
541 historical centre-via and independent Gate A holds remain. Zero opens
is unfinished; no fabrication or hardware-operation claim is authorized.
