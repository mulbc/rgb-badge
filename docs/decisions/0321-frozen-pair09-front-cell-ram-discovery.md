<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0321: Freeze the front PAIR09 cell source contacts before RAM restoration

Date: 2026-12-01
Status: Accepted for bounded RAM discovery only.

The exact three-part ADR0320 placement passes actual front courtyards and
all12 moved pads with all source Cu retained. Freeze the original source
catalogue in mechanical/review/pair09-front-cell-discovery-plan.json,
SHA-256 `bd7571e5e360fc48b0156bb2b94a116939cc0880eb83658f775843fff0585c33`, before RAM omission.

Only135 exact typed Cu items may retire: the entire120-item ROW_GATE_08
private network (all four terminals move), PAIR09's exact ROW/selector/
ground private leaves and the catalogued direct R14 supply/R30 selector/
ground leaves. The original per-layer catalogue and every outside junction
are frozen. Keep U2.18, all LED pads, all other480 poses and all19341 retained
source Cu exact and attached. Four obsolete historical centre microvias
retire with this private network;546 remain held. No new centre microvia.

Replay the10-item fixed front template translated from the preceding cell,
using exact new pin coordinates, widths and via types. Then restore ROW08
to its actual retained old port, selector8 to its actual retained original
network, and main VLED to the two-pad new power group. Use ordinary0.20 mm
Cu, full source/mutual clearance and unchanged source/mutual drill policy.
Permit at most eight new supported0.30/0.10 outer microvias and one supported
0.50/0.30 In2/In3 buried via total, including the three fixed captures. Keep
all current/default-off/package/pin/profile/rule limits unchanged.

Use bounded x72–88/y13–24 mm,0.050 mm graphs (0.025 mm refinement after
coarse failure), at most100000 expanded nodes/net and25 mm conductor/net.
Every endpoint must touch actual retained source Cu. First restore every206
original group and all retained attached Cu, GND197/VLED42/USB32, gate4/
selector3/ROW18, zero orphans and17 matching opens in RAM. A lower count
with a split group rejects the candidate. No PCB write before separately
freezing the complete successful plan and qualification. Full exact104,
independent replays, inverse/zones, faults/source/visual and all electrical/
thermal/part/stack/process/fit/independent Gate A fabrication holds remain.
