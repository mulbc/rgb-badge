<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0454 Thermistor upper-layer access comparison

Status: verified six-open routing trial. The selected 114 × 33 mm
board has seven open connections pending the electrical review.

The verified TH1 escape on the seven-open board reaches 211 In4
sample positions. Eleven have a single obstruction to an In3 capture.
In each case the obstruction is the In3 ROW_07_A trace
`07294c28-a08e-51da-81c1-c10e51d3bc9b`. One candidate aligns with
the existing TH1 via at (54.250, 15.425) mm.

Compare an additive same-layer row alternate around that capture, using
the original width and keeping the original trace in place. If the
alternate passes, compare a local interval replacement in memory and
check all pad groups, retained conductors and the stacked capture.
Selection of a changed row current path requires its electrical review.

The additive alternate is 6.168 mm long and preserves all earlier
groups across three refills. Test it as a local interval replacement
between X52.900 and X55.550 mm. Recreate the two outer portions of
the original trace at their original coordinates, preserving the row's
layer, width, endpoints and settings. Compare the complete thermistor
bridge in both directions only after the new stacked access passes.

The stacked access preserves seven opens and all earlier groups across
three refills. The forward bridge exhausts 2,911 states. An In3 reach
inventory finds 1,371 samples and no clear In2 landing. Fifteen positions
have only one obstruction, the COL_06_G In2 segment from (53.10, 15.25)
to (53.10, 17.20) mm. Compare an additive same-layer bypass around
the proposed (53.250, 15.850) mm offset core. Retain the original column
trace until a replacement passes the full geometry and refill checks.

A separate ROW_07_A comparison with movable endpoints on the existing
trace adds 1.372 mm of length, compared with 3.522 mm for the first
replacement. It preserves all groups in the additive comparison.

The same-layer COL_06_G alternate exhausts 1,135 states. An adjacent
In1 alternate uses both existing microvias and adds one 1.95 mm trace
with no new holes. All original groups pass three refills. Compare
replacing the exact 1.95 mm In2 segment with this In1 trace. Add the
offset core at (53.250, 15.850) mm and its In3 lead, then recheck the
complete stacked access and all existing groups before bridge search.

The offset core passes three refills with all 195 original groups.
The first In2 bridge search exhausts 7,146 states. A local inventory
finds 8,734 reachable In2 centers and no clear In1 capture. Compare
short additive column alternates on the three single-obstruction
faces nearest the core. Keep the verified access and all original
column copper during this comparison.

All three In1 alternates pass the additive refills. The near and far
COL_05_R replacements and their TH1 leads preserve all original
groups through three refills. Their front pockets, and the COL_05_B
comparison pocket, have no clear F/In1 capture. The nearest front
obstructions include existing LED pads. Keep LED positions unchanged.

The In2 bridge comparisons with 8 mm interior legs reach their
900,000-state bounds in both directions. Compare a longer In2 path
from the verified offset core with the same supply reservation, via
limits, and original-group acceptance checks.

Also inventory upper-layer approaches from the actual charger-side
rear trace joining TP34.1 and U41.1. Compare two aligned outer microvias
and a short In3 lead to an offset core. Require full captures, existing
hole clearance and the same verified seven-open groups before using a
landing as a bridge endpoint.

The longer In2 trial reaches the charger after 191,065 states. It
adds 62.695 mm of signal track, four outer microvias and five offset
cores beyond the thermistor escape. Refill disconnects TH1.2 from
ground. Compare an additive return from that actual pad group using
the same pad and placement, ordinary 0.20 mm copper, and at most two
outer microvias and one offset core. Retain all original ground copper
and require six matching opens, zero orphans and full original-group
preservation before considering selection.

## Endpoint replay

The shorter row detour and both offset core contacts coexist in the
[dual-core access study](../../mechanical/review/th1-dual-core-access-study.json).
The recipe replaces three tracks and adds 67 tracks and eight vias. The
TH1.1 contact at (53.250, 15.850) mm and the shared U41.1/TP34.1 contact
at (98.250, 25.800) mm remain in separate groups. Three KiCad 10.0.6
refills retain all 195 original pad groups and 20,610 unreplaced
original conductors. The replay checks new copper clearance, full
captures, hole spacing and both original plane witness sets.

## Bridge and ground findings

The long In2 bridge and the 125,719-state forward core-to-core route
both complete the signal in memory. Both disconnect TH1.2 and the same
three original lower-edge ground conductors. The thermistor retains
its local ground via stack at (53.850, 15.725) mm. Its In2 contact then
reaches a separate ground island. Near (72.686, 30.796) mm the other
In2 contact disappears, leaving a pair of original vias and their
In3 link without a live pad contact. The reverse core-to-core trial
reaches the other endpoint after 702,154 states and splits 16 original
ground pads.

The first bridge cut occurs when the In2 segment at X53.800 mm is
added to the earlier 179 route items. Adding the adjacent
(53.300, 15.900) to (53.800, 16.400) mm diagonal by itself to that
prefix also disconnects TH1.2. Local side and layer-crossing
comparisons did not preserve that return. The short row detour
retains the signal join and reproduces the ground split.

The original ground via positions and filled In2 polygons give two
sampled paths to other original ground vias. Reserve both paths in
the next bridge trial and verify the resulting filled copper and
original pad groups. The direct ground-return searches exhausted
2,309 states across four layers and 2,703 states across all six
layers. The through-hole comparison also exhausted 2,703 states.
Any selected bridge still needs six matching connection counts,
all original groups and retained copper, zero orphan copper, the
exact inherited DRC ledger, and review of the changed row path.

The farther In1 escape reaches the charger after 283,703 states and
preserves the TH1.2 return. Refill separates one four-pad ground
group (R24.2, R89.2, R90.2 and U39.3) and the three-conductor
lower-edge stitch. A short In4 ground return restores the four-pad
group. Three refills confirm six pad-group opens, seven native opens
and only those same three orphaned conductors. KiCad reports both
vias in the stitch as dangling.

The additive stitch search with the full lower-edge window reserved
exhausts 25,257 states. Compare a short In3 lead from either of the
existing stitch vias in memory. Reject any candidate whose clearance
envelope overlaps the existing In3 supply fill inside the measured
window. Keep the In4 reservation and existing power copper and process
rules. Any candidate still requires a verified refill and design-rule
replay, with the previously measured supply contacts intact.

## Six-open replay

The In3 ground-return comparison exhausts 25,463 states. Replacing the
proposed signal segment near the lower edge resolves both dangling vias.
Route CHARGER_TS on In2 through the existing lower-edge lane. The
new section clears the original In2 ground polygons on both stitch
faces. The nearest new copper is 0.60 mm from the board edge.
No original ground copper is moved.

The [six-open bridge study](../../mechanical/review/th1-six-open-bridge-study.json)
contains the exact recipe. It replaces four original tracks on
`COL_00_B`, `ROW_07_A`, `COL_06_G` and `COL_05_R`. It adds 238
tracks, 12 adjacent microvias and four offset core vias. It includes
69.127 mm of CHARGER_TS track and 1.119 mm of additive ground track.
The row detour adds 1.372 mm at the original width and on the original
layer. The three thermistor and charger pads form one group.

Run `tools/check-restored-column-routing.py --th1-bridge-study` with
KiCad's Python interpreter. Three refills preserve all 195 original
pad groups and 20,609 retained original conductors. The 20,863 trial
conductors all attach to live pads, and both original ground stitch
vias recover their In2 contacts. Native and pad-group counts are both
six. The normalized native DRC ledger retains all 104 inherited
findings, and inverse replay restores the original seven opens,
copper declarations and filled polygons. The checker writes the
trial and DRC output to the ignored Rev A build tree.

Use the six-open trial for additive routing comparisons. Selection
still requires electrical review of the altered row current path
and the long charger temperature-sense connection. The
[part-number data sheet](https://www.mouser.com/datasheet/3/76/1/NCU15XH103F60RC.pdf)
and [series land and package guidance](https://www.mouser.com/pdfDocs/ncu15.pdf)
support the existing part identification. Murata's controlled
delivery specification is still needed for the release review.

The existing TH1 lands are 0.40 × 0.50 mm on 0.85 mm centers, giving
a 0.45 mm inner gap. The project footprint description says
0.45 mm lands and a 0.40 mm gap. The series drawing gives a 0.40 mm
gap and a 0.40–0.50 mm land length. Compare a 0.45 × 0.50 mm land
at each existing center in the ignored six-open trial. Retain
placement, pads' nets and all routing. Treat the comparison as
layout evidence until the controlled drawing and electrical review
support any footprint change.

The land comparison keeps six opens and all original groups through
three refills. Native DRC initially flags only the footprint library
mismatch. With the same land sizes in a local trial library, the DRC
ledger matches the 104 inherited findings exactly.

For electrical review, the rectangular copper calculation at 20 °C
uses `R = ρL/(wt)`, a nominal width of 0.20 mm and either 17.5 µm
or 35 µm assumed finished copper. The added row length contributes
6.76 mΩ or 3.38 mΩ respectively. The new CHARGER_TS track contributes
0.341 Ω or 0.170 Ω respectively, or 26.6 µV or 13.3 µV at the
78 µA upper bias from the TI data sheet. These are trace-only
estimates. Finished copper dimensions, vias, return voltage,
switching noise and thermal behavior require review.
[Copper resistivity reference](https://www.govinfo.gov/content/pkg/GOVPUB-C13-0623ad8ee79f1b1d92b7a3d7465714eb/pdf/GOVPUB-C13-0623ad8ee79f1b1d92b7a3d7465714eb.pdf#page=7).
