<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0447: Compare a front-layer latch bridge between qualified endpoints

Date: 2026-12-14

Status: Ignored RAM comparison.

On the five-open gauge trial, the two previously complete latch
variants overlap the new gauge route near X42–44.7 mm. Compare a
local replacement of only the affected proposed latch segments
between their actual held endpoints. Keep the gauge route, all
original copper outside the existing clock exceptions, the
verified latch accesses and the original electrical settings.

The four-open SCLK trial has 24 usable B/In4 latch capture positions
and no In3 exit in the two tested pockets. The smallest obstructions
include the original MODE_BOOT_N In3 lead and the original legacy
via at (84.100, 8.950) mm. Compare an additive boot connection
between existing In1 and In3 contacts with the proposed latch capture
reserved. Leave the original boot copper and every existing
connection in place during the comparison. This authorizes no
change to boot behavior or to the original boot stack.

The additive boot comparison exhausts 8,589 states. A 5 µm
capture inventory finds six positions near (83.705, 9.260) mm
where the remaining copper obstructions are one In4 COL_05_R
track and one In3 COL_05_G track. Compare separate additive
detours on their existing layers around one such latch position.
Keep the two original tracks present until both alternatives
clear the capture envelope and preserve the complete board
connectivity. Any interval replacement must separately pass
the hole, copper, refill and original-group checks.

The in-memory separation leaves one pad isolated on each of
COL_05_R and COL_05_G, with all other original groups preserved.
Compare reconnecting those actual groups through their existing
contacts while holding the candidate latch stack. Before any
full latch route, require both column groups, all retained
conductors and the verified SCLK connection to coexist.

The U1-facing capture at (79.40, 9.70) and module-facing capture at
(33.25, 7.55) each have a real physical connection to their respective
latch group. The combined endpoint input passes three nine-open refills
with the original supply groups and retained source copper intact.
It uses 25 outer microvias and six cores. Permit these 25 exact outer
accesses for this front-only comparison. The two additional outer
accesses beyond the earlier complexity bound are in the module-side
stack and support eliminating lateral travel through the power planes.
Use no further drilling for this comparison.

Compare ordinary 0.20 mm front copper between the two actual captures
with the unchanged 0.20 mm clearance and edge rules. Keep the 180 mm
latch and 220 mm total conductor limits and the four exact substitutions
already scoped in ADR0446. Require eight native and physical opens,
full original group and retained copper preservation, unchanged supply
faces, and zero orphans. All exact design-rule, replay, independent
electrical, and fabrication gates remain in force.

The front-only bounded graph exhausts 591 states. In1-only and In2-only
comparisons exhaust 191 and 558 states respectively. The complete
unrestricted bridge from the front capture cuts seven original USB supply
pads and three protected-battery pads and is rejected. Compare a front
backbone with short In1 crossings and at most four additional supported
F/In1 microvias. Keep the original clearance, actual hole checks and
unchanged source-group acceptance. This comparison excludes lateral
routing on the interior supply planes and adds no core drill.

The combined endpoint evidence is frozen in the
[module access study](../../mechanical/review/latch-module-front-access-study.json).
The four-transition front/In1 comparison exhausts 83,163 states. The
existing nine-open board remains the selected routing study.

Compare the same two endpoints in the supported six-layer graph with
transition limits enforced during search rather than after extraction.
Allow up to four new outer accesses and two new offset cores, all
screened by the physical rules. Keep the lower-edge supply exclusion
from ADR0446. Use the same conductor ceilings and strict original-group
and eight-open acceptance. This is an alternative bounded CAD comparison.

Run `tools/check-restored-column-routing.py --latch-endpoints` with the
KiCad Python runtime to reconstruct the two published plans together.
The independent check verifies exact source geometry and retained copper,
all 31 full via captures, physical drill spacing, the actual U1.27 and
R4.1 front connections, and all original groups over three nine-open refills.

The six-layer endpoint graph with via counts and the broad supply exclusion
exhausts 1,212,340 states. A comparison with the narrower ADR0446 reservation
keeps the same physical and source acceptance requirements.

In the bounded route search, keep a separate state for each grid
position, layer, and pair of outer and core via counts. An earlier
one-state-per-position search could discard an approach with more
remaining vias in favor of one that reached the same point at lower
cost. Compare both directions with the existing four-outer, two-core
limits and focused supply reservation. Native geometry, refill and
eight-open acceptance remain unchanged.

The reverse search with separate via counts reaches its two-million-state
bound. Compare a search that expands from both endpoints and joins only
when the combined route stays within the same via limits. Check spacing
between vias across the two halves before attempting the native refill.
The same focused supply reservation and original-group acceptance apply.

Both single-direction searches reach 2,000,000 expansions using separate
states for the counted vias. Neither reaches a complete latch join.
The result is a bounded negative, rather than a proof of disconnection.

The search from both ends also reaches the 2,000,000-state bound.
Compare a 0.10 mm discovery grid with leads snapped to actual grid
centres, preserving full native geometry screening and the same
endpoint, via, length and source acceptance checks. The coarser grid
reduces the number of positions per area. It is a separate bounded search
and cannot establish feasibility outside its sampled geometry.

The 0.10 mm two-ended comparison exhausts 1,093,936 states. The input
reconstructs nine native and physical opens, with no original-group
splits or orphan conductors. No complete latch closure was produced
by the via-count or two-ended comparisons.

## Offset inner-layer access with the four-open SCLK trial

Moving the proposed SCLK B/In4 via from (83.250, 8.900) mm to
(83.050, 8.675) mm and adding a short In4 lead restores its original
three-pad group. The original U1 placement and original column copper
stay in place. LAT now leaves U1.27 at (83.725, 8.650) mm and turns
through In4 to an offset In4/In3 via at (83.500, 8.925) mm.

The [replay recipe](../../mechanical/review/latch-offset-inner-access-study.json)
preserves earlier groups through three refills at four opens and
retains all 104 inherited findings. The temporary LAT In3 via adds
one dangling-via finding pending its trace to the module. A
six-layer search from this capture exhausts 252 states, so the
complete LAT connection remains open.

At a 0.025 mm grid, allowing a local In1 crossing leaves the same
985 reachable states. Adding the established 0.50/0.30 mm
through-hole comparison also exhausts 985 states. An independent
0.00625 mm local copper and drill scan starts at the two verified
LAT access vias. It reaches 4,389 sampled positions on B.Cu,
8,473 on In4.Cu and 1,907 on In3.Cu. None reaches the edge of the
local window or a new layer transition, including the through-hole
option. The scan preserves all copper and uses the existing
0.20 mm conductor and clearance. Its result applies to the sampled
geometry with the verified SCLK relocation in place.

The same read-only scan finds 726 possible B/In4 capture positions
blocked only by the original In4 `COL_05_R` segment at y = 9.400 mm
between x = 78.100 and 85.400 mm. When that exact segment is
excluded from the geometry inventory, reachable In4 copper meets
the west boundary of the scan at x = 82.250 mm. One sampled
transition is at (83.750, 9.175) mm. This identifies a separate
single-column alternative to the earlier red-and-green comparison
near (83.705, 9.260) mm. No original copper was removed from the
trial board.

An additive detour between the original red-column segment endpoints
around (83.750, 9.175) mm exhausts 113,262 forward and 2,574 reverse
states. At the northmost single-obstruction landing
(83.775, 9.14375) mm, an In4-only search exhausts 14,452 states
and a six-layer reverse search exhausts 2,486. None clears a
replacement path between the original endpoints.

A full-span geometry-only search excludes that same red-column
segment and includes the verified module-side access. The 0.05 mm
search exhausts 7,650 states without reaching the module.
The finer 0.025 mm local inventory reaches x = 76.700 mm on B.Cu
and x = 77.475 mm on In3.Cu. The nearest sampled In3/In2
transition west of x = 80 mm is blocked by `COL_10_G` and
`COL_12_B` near (78.675, 8.800) mm. One B/In4 transition
near (79.150, 8.700) mm is blocked only by a proposed SCLK
segment. Both results are geometric dependencies without a
trial-board change.

Excluding that proposed SCLK segment as well increases the
full-span search from 7,650 to 8,708 states. It adds reachable
positions on In4.Cu within the same extent and still cannot reach
the module. Moving those two segments alone has no verified
end-to-end route.

On the two-open 114 × 34 mm trial, the U1.27 offset In3 access
and the existing R4.1 front access recipe coexist through
three refills. The USB joins and all earlier groups survive,
with zero orphans. The only additions to the 104 inherited
findings are the two expected dangling latch captures. The two
ends still require a connecting route.

The 0.00625 mm controller-side screen on that two-open input
repeats the original LAT pocket counts on B.Cu, In4.Cu and
In3.Cu. The wider outline and USB reference do not add a
legal transition out of the controller pocket.

Compare the single red-column obstruction on a disposable copy
of the two-open study. Keep the existing U1.27 offset access and
use a short B.Cu lead from its outer capture at (83.725, 8.650)
mm to the alternate B/In4 landing at (83.775, 9.14375) mm.
The comparison may omit only the recorded In4 `COL_05_R` segment
from (85.400, 9.400) to (78.100, 9.400) mm while searching for
an alternate between the actual separated red-column groups.
Require all earlier connections and retained conductors, with the
verified USB pair, original clearance and drill rules, and fixed
component placement.

Retaining both red-column tails leaves a 0.825 mm interval
around the alternate via. A short In4 detour via y = 9.600 mm
clears all other objects except one original `COL_04_B` track
from (82.850, 9.850) to (85.500, 9.850) mm. In a separate
coupled study, compare moving only that blue interval around
the red detour. Restore both column groups and every other
original connection before attempting the complete latch join.

The exact 0.20 mm B.Cu lead to the temporary latch landing uses
the centres (83.725, 8.650), (83.675, 8.700),
(83.675, 9.04375) and (83.775, 9.14375) mm. The isolated red
group comparison exhausts 233 forward and 9,324 reverse states
on a 0.05 mm grid. At 0.0125 mm, the forward comparison
exhausts 3,420 states, both with and without the two red tails.
The reverse tail comparison exhausts 123,733 states.

The local paired In4 comparison finds a red/blue passage only
when it also reserves the two adjacent `COL_04_R` segments
from (85.600, 10.300) to (83.200, 10.300) and from
(83.200, 10.300) to (83.200, 10.400) mm. The three-net
parallel In4 comparison cannot reconnect that third column.
Compare a separate multilayer restoration of the same two
`COL_04_R` intervals with the first two detours in place.
The full acceptance condition remains restoration of all three
column groups and every other original group and retained
conductor.

With the red and blue detours reserved, both search directions
rejoin `COL_04_R` through B.Cu using two 0.30/0.10 mm
B/In4 microvias. Connect the last In4 segment to the exact
(85.600, 10.300) mm junction so the retained 0.050 mm segment
has both ends connected. Three refills retain the 190 pad groups,
all copper except the four declared intervals, and an identical
USB reference fill. The 104 inherited findings are unchanged.
The three unused temporary LAT accesses account for the only
additional DRC findings. Both clocks remain open.

The wider isolated blue restoration reached its 450,001-state
bound in each direction. In the preliminary three-column trial
before the third column was rejoined, the full LAT search exhausted
266 states on the 0.05 mm grid. A separate 0.025 mm scan on the
restored trial reaches 1,056 local sites. Geometry-only exclusion
of the single B.Cu `CHARGER_EN2` segment
`df5724e4-dc31-4269-9a45-13d0073f902d` from (83.375, 9.850)
to (87.050, 9.850) mm expands that pocket to 10,741 sites and
reaches the local window boundary. Excluding the second adjacent
charger segment reaches 12,293 sites. Excluding the single closest
`COL_05_G` segment reaches 1,918 sites without leaving the window.

Use a read-only conditional geometry search to determine whether
that single `CHARGER_EN2` interval opens a complete LAT corridor.
Compare the clock endpoints both with and without the three
column detours. The search must leave the original board intact
and can establish only a geometric path. Any follow-on same-net
charger bypass requires its own exact scope and restoration of
all original charger contacts, unchanged mode, fail-safe and
charge limits, original groups and DRC. The earlier full additive
bypass in ADR0437 did not connect.

With that one charger segment excluded, the full 0.05 mm
search exhausts 6,944 states on the baseline endpoint trial
and 6,112 states with the restored columns. Both reach only
B.Cu, In4.Cu and In3.Cu near U1, without a path to R4.
The charger trace is unchanged in the replayed trial.

Replay the exact four replacements and three temporary latch
accesses with
`tools/check-usb-paired-access-study.py --four-edge --wider-outline --include-latch --latch-column-detours`.

The conditional 0.025 mm full-span inventory reaches 24,127 sites
over the wider local window. Every reachable through-board
capture has at least four further conflicts. The two least
obstructed groups are near (81.000, 9.250) and (76.950, 5.475)
mm. The first conflicts with `ROW_SEL_00`, `LED_SCLK`,
`COL_05_R` and `COL_10_G`. The second conflicts with
`ROW_01_A` and all three column-08 traces. The inventory leaves
those tracks and the charger trace intact.
Before considering any copper replacement for either group,
compare the two locations as geometry-only F.Cu targets from
the real module-side latch access. This test treats the target
as a waypoint, creates no via, and preserves the charger and all
other input copper. A waypoint route cannot qualify the clock
or authorize a row, column or drill change.

The F.Cu-only routes from R4.1 to each waypoint exhaust 17,357
states, reaching no farther east than x = 36.700 mm. Supported
multilayer searches reach the 450,001-state bound for each
waypoint without a join. Neither result qualifies a portal.

A 0.025 mm local F.Cu clearance scan from R4.1 identifies two
individual segments of `DISPLAY_CLEAR_OK` whose conditional
exclusion extends the east edge from x = 36.725 to 39.750 mm.
Compare each independently against both distant F.Cu waypoints.
The comparison may exclude that exact segment from the geometry
model only. All display-clear connections, default behavior
and retained copper are required for a physical successor.

Across the full F.Cu graph, the two individual exclusions
exhaust 48,072 and 48,495 states at both waypoints. They
reach the top routing margin at y = 0.700 mm but stop east
at x = 40.150 mm. Compare the top margin as a geometry-only
continuation for both waypoint pockets. This checks whether
a top-edge corridor could help before changing any outline
or accepting any safety-control trace substitution.
Also compare a direct supported-layer approach from R4.1 to
the existing F.Cu top margin. Keep the display-clear copper
in place. If a path reaches the margin, check its exact holes,
reference continuity and every retained group before treating
it as a usable routing lead.

The R4.1 group reaches (32.700, 0.700) mm on F.Cu through a
short In1 crossing and two F/In1 microvias. The exact lead
passes native clearance, hole checks and three refills at two
opens with every original connection retained. The end-of-track
warning at the margin replaces the prior unused module via
warning. The two unused U1 latch vias and 104 inherited
findings remain. The lead is part of the same replay.

The top-margin front graph cannot reach the projected targets
with four through eight additional through-via obstructions.
The first reachable sampled target, (85.150, 10.950) mm, has
nine additional obstructions. Do not expand the outline based
on this comparison. Screen staggered transitions through the
inner layers as a geometry-only alternative to clearing the
entire through-via footprint in one location.

The smallest sampled In3/In2 core opening has three additional
obstructions. Test the eleven-site pocket near (80.450, 10.325)
mm with only the recorded charger segment and exact conflicting
`COL_02_G`, `COL_12_G` and `ROW_03_A` intervals excluded
from clearance. Search from U1.27 to the F.Cu top margin.
The trial creates no copper. A viable path would still require
full restoration of every excluded conductor group, independent
row-path review and the original connectivity and DRC checks.

The conditional U1 search reaches F.Cu at (94.250, 0.700) mm
after 29,159 states. The route uses the In3/In2 core at
(80.750, 10.650) mm and approximately 46.8 mm of track.
Check the exact path in RAM for self-clearance, drill spacing,
filled-zone continuity and the surviving groups. Report the
four original interval conflicts individually before attempting
replacement. The qualified R4.1 lead and the conditional
U1 approach remain separate. No open is closed by this result.

All 80 added conductors of the conditional approach pass the
native copper check. The drill audit reports four close pairs
with disjoint spans. The three RAM refills preserve the U1
lead, all unrelated groups and zero orphan copper. The only
split groups are the four deliberately interrupted nets.

Retain the exactly collinear original tails while comparing
restoration of these four groups. Both column intervals have
remaining endpoints at x = 80.200 and 81.300 mm on y = 10.750
mm. The charger-control interval runs from x = 83.850 to
86.075 mm on y = 9.850 mm. The diagonal row interval runs from
(80.472222, 9.785417) to (81.094444, 10.077083) mm. Keep the
existing signal widths, supported via types, hole clearances,
all other retained copper, and complete charger-control
and row paths. The comparison remains in RAM.
Compare a direct F.Cu continuation from the qualified module
lead to the conditional U1 top-margin endpoint with the present
outline and every original conductor in place. The far endpoint
is a geometry waypoint until all four groups are restored.

The existing F.Cu outline search exhausts 47,985 states at
x = 40.150 mm. In a separate disposable comparison, move only
the top edge from y = 0 to y = −1.000 mm to test a 114 × 35 mm
outline. Project one 0.20 mm F.Cu track across the new margin
on y = −0.350 mm, with short perpendicular leads to the two
latch access points. Keep the lower edge, all parts, USB routes
and all original electrical requirements. Verify the existing
0.50 mm copper-to-edge rule and physical copper clearance.
This comparison does not select the outline or establish fit.

The proposed 114 × 35 mm outline leaves 0.55 mm from the
0.20 mm span to the new top edge. The three projected pieces
clear retained copper in the geometry check. No board was
selected.

In the first coupled restoration order, native refill checks
accept `ROW_03_A`, `CHARGER_EN2` and `COL_12_G`. The remaining
`COL_02_G` trials reach a 180,001-state bound and exhaust
25,300 states from the other group. The remaining split is
confined to `COL_02_G`. Check its actual separated-group
frontier with the three verified restorations in place.
Prefer comparisons that move only the new LAT approach
before considering any further original-copper exception.

Removing only the new latch core expands the column pocket
slightly without reaching the far group. Excluding the eight new
LAT items touching In2 together reaches 708 sites on the far
column group. Compare replacing precisely that new LAT interval.
First restore the exact original COL_02_G trace with the other
three restorations in place. Use the upper margin span as actual
module-connected copper in RAM so the replacement LAT search
targets two real pad groups. Preserve all other copper and the
full clearance, drill and connectivity acceptance conditions.

The column-first ordering also restores the other three groups.
With the original column reinstated and the eight proposed latch
items omitted, the exact replacement search exhausts 22,304
states at two opens with no split groups or orphan copper.
The core inventory finds no location obstructed solely by
proposed copper. At the original proposed core centre only
`COL_02_G` blocks the capture.

Compare the entire 114 × 35 mm routing window with the original
conditional latch approach, the clear top span and the three
restored groups in place. Seek only the actual `COL_02_G` join.
Preserve every other connection and check the resulting board
before qualifying either clock. This comparison remains in RAM.

The full-window column search finds a geometric join from
U1.15 after 37,292 states. Refill rejects it because it splits
VLED and ground. Compare the same search while keeping new
In2 copper away from the rejected diagonal and its nearby
transition, inside x = 82.50–85.45 and y = 12.30–15.55 mm.
Require original VLED and ground continuity after refill.
The reverse approach sees a geometric join after 46,819 states
and refill rejects it for splitting VLED. Both attempts occupy
the same In1 crossing near (79.7, 20.3) mm. Test that area
separately from the In2 guard to locate the actual plane cut.

Layer-by-layer refill reproduces the VLED split with the In1
subset of each rejected route and the two-pad ground split
with the forward In2 subset. Neither F.Cu subset splits an
existing group. The In2-only guard preserves ground on the
next forward route, but both directions still split VLED.
Compare both guarded areas together, adding the In1 exclusion
at x = 78.40–83.10 and y = 19.40–20.80 mm.

Both guards together reconnect the column after 48,427 states.
Three refills record one matching native and physical open,
`LED_GCLK`, with all 190 original groups preserved, no orphan
copper and the same USB reference fill. KiCad retains all 104
inherited findings and adds seven warnings for unused temporary
tails and accesses. Clean up only those trial features and
confirm the exact ledger before qualifying the one-open board.

Cleaning the original seven temporary features leaves five
revealed dangling leaf segments. Compare pruning these exact
five warnings in the separate board, keeping every original
pad group and retained conductor attached. The segments are
`789421fc-3790-5c3a-90c2-177097170632` and
`e6de39f5-1e58-55f3-a5a8-398c525de527` on COL_02_G,
`1bb5ddf2-0998-45bf-8056-af1ed1a08034` and
`ab7c21f7-432a-49a0-b5a4-1637ffc6511c` on CHARGER_EN2,
and the trial access leaf `96c6074c-e0a6-5485-9e36-6803b8946bb1`
on LAT. The charger contacts and existing electrical limits
must be identical after the change.

The first leaf cleanup preserves one open and reveals the
next dead ends on the same three nets. Follow only these
reported branches in the disposable trial. At each refill
preserve every live pad group and every conductor outside the
exact pruned items. Stop pruning a branch if it reaches a
live contact, a net other than the recorded three, or an
inherited finding. Record the complete changed-copper inventory.

Two reported tracks contain the exact live taps for the new
routes. Retain the COL_02_G trace from (75.500, 23.850) to
(75.716666, 21.269696) mm on F.Cu and CHARGER_EN2 from
(82.000, 4.050) to (82.000, 5.541477) mm on B.Cu. Trim only
the ends beyond those contacts, and check both exact junctions
and all original pad groups after refill.
At the other charger tap, retain the In4 portion from
(93.302941, 11.677941) to (94.250, 12.625) mm. Removal of
the entire original interval fails the charger connectivity
check, so preserve the live portion in the comparison.
Retain the live In2 COL_02_G portion from (88.950, 9.400)
to (85.878181, 9.400) mm at the other column tap. Verify
the junction before treating the last dangling branch as removed.

The cleaned 114 × 35 mm comparison has one matching native
and independently counted open, `LED_GCLK`, and the exact 104
inherited DRC findings. The selected 114 × 33 mm checkpoint
remains unchanged. Replay the full comparison with
`tools/check-usb-paired-access-study.py --four-edge --wider-outline --include-latch --latch-column-detours --latch-one-open`.
The comparison changes the physical charger trace and row
current path. Electrical review, fabrication stack and Gate A
requirements remain in force.
