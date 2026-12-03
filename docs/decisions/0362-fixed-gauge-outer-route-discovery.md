<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0362: Fixed gauge outer-layer discovery on the14-open source

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

Use selected14-open source SHA
d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709.
All19161 original Cu,483 part poses,202 pad groups and existing rules stay
fixed. U35.2/3 remains a separate two-pad +BAT_GAUGE_SW group; the original
six-pad switch/buffer/pull-up/bypass group is its actual target. Do not
repeat ADR0125's empty45 mm target-radius mistake: include the entire target
group with an80 mm endpoint radius and record both endpoint counts.

Earlier33-open B/In4 searches exhausted384131 states; accepted subsequent
row-cell retirements materially change original B corridors. Recheck only
ordinary0.20 mm B/In4 routing with supported0.30/0.10 mm microvias,0.025 mm
grid and400000 expanded states across the existing0.7–113.3/0.7–31.8 mm
board search rectangle. Native foreign/source/own-pad Cu and all source/new
drill rules remain unchanged. No unsupported legacy-hole or same-span aligned
exception is permitted. Cap a completed route at120 mm and12 new microvias.

Only RAM geometry is authorized: no PCB or part/net/footprint/profile/zone
change, retirement,current/protection/threshold change or fabrication.
Preserve all202 groups/all19161 attached original Cu,GND197/VLED42/USB33;
the actual full eight-pad gauge group,13 matching opens and zero orphans
are prerequisites to a future full plan and all native104/replay/inverse/
fault/source/visual gates. Manufacturer MAX17048/MAX17049 PDF is currently
inaccessible and no local copy was found; adopting a candidate additionally
requires rechecking the manufacturer pin/package pages. The owner has been
asked for a local path. Do not reinterpret CELL/VDD or waive qualification.
All bypass/return/bus/rail-transition/process/stack/fit/Gate A holds remain.

Both forward weight1 and reverse weight2 searches reach their400000-state
bounds without a path, with360 source/4359 target endpoints. No Cu or PCB
is produced. The forward raw report queried the native count after refill
without rebuilding connectivity and recorded a stale zero; this is explicitly
not progress. A separate rebuilt source audit confirms14 matching opens,
all202 groups/all19161 attached Cu. The corrected reverse report also shows14.
Freeze the evidence in mechanical/review/fixed-gauge-outer-discovery-14.json;
bounded failure does not establish global infeasibility or remove the
manufacturer-document recheck prerequisite.
