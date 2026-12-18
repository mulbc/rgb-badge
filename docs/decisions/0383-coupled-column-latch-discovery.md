<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0383: Test one explicit column-segment replacement to unlock LAT

Date: 2026-12-04
Status: Accepted for bounded RAM-only coupled discovery; no PCB selected.

The0378/0381 ordinary access graph is enclosed. The0382 local0.12 mm
comparison also exhausts12432 points without a copper-clear capture; no
narrow rule is adopted. At actual U1.27 the0.30 mm capture clears B.Cu,
but In4 COL_05_B segment b5fba1d8-a4db-52d4-aa02-4b3fb7d808ee crosses its
centre. This explains why further global search cannot establish that
local access. Preserve all unsuccessful evidence and unchanged12-open board.

Permit explicit replacement of only that original0.20 mm In4 segment,
84.750,8.900→77.950,8.900,with a complete ordinary0.20 mm COL_05_B detour.
This intentionally supersedes0378's no-retirement constraint for exactly
one named conductor; it does not silently call that conductor retained.
All other19652 original attached Cu,all200 original pad groups,all483 exact
parts/pads/poses/fields/nets and every profile stay fixed. Retained original
Cu must remain attached to its same original pad group after the full route.
Freeze the exact retired signature so the inverse can restore it.

In RAM only,remove that segment and add a supported0.30/0.10 mm B/In4 LAT
capture at actual U1.27 (83.750,8.900) only if actual foreign Cu and every
physical hole clear unchanged rules. First rejoin the existing COL_05_B
source and sink groups around that capture,then route LED_LAT to its
existing module-side group. Temporary column splits are not accepted
progress or PCB candidates. Require complete column restoration and LAT
join,all200 original groups/all19652 retained original Cu,11 matching opens,
GND197/VLED42/USB33/APP47,complete separate CC1/CC2 and zero orphans.

Use the0378 physical six-layer/0.025 mm eight-neighbour graph,up to2000000
states per direction,ordinary0.20 mm Cu/0.20 mm clearance and unchanged
0.25 mm physical hole spacing. At most16 supported outer0.30/0.10 mm
microvias/eight offset0.50/0.30 mm mechanical cores; no through or centre
microvia,narrow track,rule relaxation or unsupported projection exception.
Bound column replacement30 mm,LAT180 mm,total210 mm. Exact TLC59581RTQT
pin25 remains OUTB5,pin27 LAT; source package/pins were rechecked in0378.
Column current/IREF settings remain unchanged. Extra series resistance,
headroom/current capacity,LED timing/return/noise and all process/thermal/
fit/controlled-stack/541 historical centre-via/Gate A holds remain open.

Freeze the complete replacement/addition/contact plan before an ignored
PCB. Require exact104 native payloads,stable independent replays,inverse
retirement restoration/raw geometric proof,fault/source/visual gates and
separate selection. No hardware-operation or fabrication claim is authorized.

For the column's newly exposed In4 endpoint only,permit an exact local
0.005 mm graph,x84.2–85.5/y7.5–9.4,100000 states,to locate a clear supported
In3/In4 capture reached from the retained84.750,8.900 source capture.
Use ordinary0.20 mm Cu and all unchanged Cu/hole checks. This computational
refinement creates only partial unselected access; it changes none of the
complete coupled-route,retirement,qualification or selection requirements.
