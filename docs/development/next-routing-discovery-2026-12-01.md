<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Routing continuation from the18-open checkpoint

The canonical source remains the fully qualified R12 checkpoint,
`led-r12-gate-routing-trial-114mm`, SHA-256
`4db2f9aaeae8bffb0bf4a45946a0ae8c7b59a8f256ab964cb46d4148c8dabf0c`.
Both hosted checks of bc820b79881c6f3c1c52c0348527524d609cfd9b pass;
links are recorded in the R12 checkpoint. No successor PCB is selected.
These are native CAD calculations on unbuilt coupon Rev A, not measurements.

The [frozen discovery plan](../../mechanical/review/next-routing-discovery-plan.json)
records bounded failures and the new front-cell placement. Exact R13's
24684 bottom placements produce24442 courtyard and242 moved-pad copper
rejections. No complete lead pair is inferred. The source remains18 opens.
`python3 tools/screen-r13-bottom-gate.py` replays this bounded study.

The fixed heartbeat input has no clear ordinary-width1.5 mm straight
pad-contact ray in its5-degree/0.025 mm sampled screen. Six candidate
B/In4 accesses include a copper-clear point0.5 mm above the pad, but no
clear lead from the actual pad is established. This is not a global
impossibility proof, nor permission to narrow copper or waive clearance.

The exact bottom PAIR09 pivot first overlaps PAIR07's courtyard. All six
downward offsets and198 lateral offsets fail actual contact, source copper
or courtyard gates. Source13-item private-leaf/gate-capture catalogues were
made before RAM omission; no source PCB was changed. A supported gate
access at76.4,18.3 is native-clear, but the proposed B supply template hits
ROW_SEL_15/06. Coordinated lower-layer discovery finds no clear supported
VLED capture within0.65 mm of the actual power pad at the selected bottom
pose. It stops before a complete restored cell; no17-open result is claimed.
ADRs0314–0319 preserve exact bounds, outside contacts and rejection reasons.

A front placement is now native-clear: PAIR09 F83.4,20.1/270 degrees,
R14 F83.1,22.1/0 and R30 F83.7,17.9/0. All265 actual front courtyards are
checked, all12 moved pads clear source copper, every other480 pose stays
fixed and every19476 original copper item is retained. Exact Panasonic
ERJ2RKF1001X/ERJ2RKF1003X identities and all original numbered nets stay
unchanged. PAIR09's trial package is not approved by placement geometry.
`python3 tools/check-next-routing-discovery.py` verifies the portable scope;
KiCad Python running `tools/screen-pair09-front-cell.py` replays exact native
identities, original13-item contact catalogue, front courtyards and pads.

The next work is to catalogue exact private source branches for this front
cell and define a coordinated restoration. Original ROW08 has18 pads/30
copper items; selector8 has3 pads/316 Cu and its fixed U2.18 terminal at
105.9875,4.975; gate8 has4 pads/120 Cu, all four terminals on PAIR09/R14.
These inventories are not retirement authorization. Preserve the selector's
fixed U2 port and every original LED/ground/power group. Moving the three
parts alone breaks connections and is explicitly not a complete candidate.

Raw evidence remains ignored in `hardware/coupon/rev-a/build/` under
`r13-gate-discovery/` and `pair09-cell-discovery/`; source plan stores exact
hashes. No vendor material or manufacturing output is committed. All550
historical unsupported centre holes, zero-open work, electrical/default-off/
thermal/timing/process/stack/fit/part qualification and independent Gate A
remain unfinished. Fabrication is prohibited.
