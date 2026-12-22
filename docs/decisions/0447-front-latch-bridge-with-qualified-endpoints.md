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
