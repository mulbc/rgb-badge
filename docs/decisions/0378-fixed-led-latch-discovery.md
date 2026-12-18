<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0378: Search a fixed-part LED latch connection in RAM

Date: 2026-12-04
Status: Accepted for bounded ignored RAM discovery only.

Use the unchanged selected12-open source6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.
Search LED_LAT between the existing U1.27 and module-side group. Do not
change clock/LED current,logic polarity,boot/reset/programming default-off,
IREF settings,firmware or any component/pad/track already selected.

Visually rechecked cached TI TLC59581 SLVSCZ9A pages3–4 and exact RTQ0056E
land page28,SHA c7a736e612dc1ff55057c1c4aa0409e26d401881e6ddb1c65f57fe4b8bfe2cfc.
LAT remains pin27,with the unchanged0.5 mm pitch/0.60×0.24 mm lands,
7.8 mm row spacing and5.7 mm thermal pad. Exact TLC59581RTQT remains fixed.
The0377 module review confirms exact ESP32-S3-WROOM-1U-N16R8 pin18/IO14
and existing land geometry. No package variant or MPN substitution.

Permit the0377 ordinary0.20 mm/supported-hole graph and bounds for this
separate net:physical B/In4/In3/In2/In1/F,0.025 mm eight-neighbour steps,
x25–109/y0.7–31.8,600000 states per direction,180 mm signal,at most16
outer0.30/0.10 mm microvias/eight offset0.50/0.30 mm mechanical In2/In3 cores.
Use unchanged0.20 mm Cu and0.25 mm physical hole clearances. No new centre
microvia,through via,aligned mechanical stack or projected unsupported-hole
exception. Screen every actual source/new conductor and physical hole.

Every200 source group/all19653 original attached Cu,all483 parts/profiles,
GND197/VLED42/USB33/APP47,CC1/CC2 and all reset logic must remain exact.
A complete candidate needs11 matching opens,no orphans and a full joined
LED_LAT group. Do not combine independent discoveries without rechecking
all source/new interactions and all original groups/attached Cu in RAM.
Freeze the complete plan before any ignored PCB; require exact104,stable
replays,inverse geometric/raw source proof,fault/source/visual gates and
separate selection. Existing signal timing/edge/return/noise,thermal/current,
controlled-stack/process/fit,541 historical centre-via and Gate A holds
remain. This authorizes no fabrication or hardware-operation claim.
