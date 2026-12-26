<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0448: Screen U1 placement for a shared clock escape

Status: RAM feasibility comparison.

ADR0432 tested translations up to 0.075 mm with the original copper
fixed. Compare translations up to 1 mm in either axis on a 0.125 mm grid
using the same exact RTQ E footprint and orientation. The screen records
actual moved-pad overlaps, courtyard collisions and the original
conductors contacted by each live pad. Rank the nearest poses by the
number of foreign copper conflicts and lost direct copper contacts.
For poses without foreign pad or courtyard conflicts, screen the three
clock escapes together using full supported via captures and physical
spacing. Keep the USB data contacts and adjacent copper fixed.

Read-only conflict diagnostics may identify specific candidate conductors
for later rerouting. An actual reroute or part move in a successor requires
a separate exact geometry record, restoration of every original live group,
and the original design-rule, safety and selection checks. The placement
comparison leaves the selected board, power controls and all part values
intact.

The 289-pose comparison includes the original position. All 288 nonzero
translations retain foreign copper conflicts. The minimum-conflict
translation (0, +0.125 mm) has 46 pad-to-copper conflicts involving 45
distinct items and loses one direct IREFGND contact. The original pose
has zero external pad conflicts and 60 direct contacts across 54 pads.

Keep U1 fixed for the next comparison. Search bent bottom-layer leads
from the three actual clock pads on a 0.025 mm grid within 2.0 mm of each
pad. Compare the selected source and the verified ADR0444 restored-column
input, with full B/In4 via captures and actual physical hole spacing.
Record exact blockers and shared via choices. This is a read-only access
screen. All original copper and existing source exceptions remain scoped
by their respective decisions.

The selected input has zero clear B/In4 choices for all three clocks.
The restored-column input has one usable existing LAT access, 145
individually clear SCLK choices and no GCLK choice. These are bounded
local results, not completed routes. GCLK's principal In4 obstructions
are two retained COL_15_B segments. Preserve both.

Start the SCLK routing comparison with the clear supported B/In4
microvia at the existing U1.28 pad center (83.25, 8.90) mm. Refill the
ADR0444 restored-column input and confirm that all 197 original groups
and all 20,242 retained conductors survive. Search from the actual pad
group to the existing controller-side SCLK group. Use ordinary 0.20 mm
copper, full captures, the existing hole and edge rules, and the same
geometric and via bounds as the latch comparison. Preserve the three
previously scoped replacements and the open LAT access. No new
original copper replacement is authorized by this SCLK comparison.

The exact SCLK pad-centered capture passes full copper and drill checks
and an independent nine-open refill on the restored-column input.
The first complete SCLK search exhausts 8,261 states. A fixed-position
GCLK collision inventory finds the smallest conditional
COL_15_B-only obstruction set at (82.775, 8.60) mm. Four retained In4
segments block that capture. The inventory omits nothing from the
board and does not establish that these four segments can be replaced.

Compare SCLK on the independently checked ADR0446 row-bypass input
using the same pad-centered capture and the unchanged original
groups, retained source copper, and physical and acceptance limits.
The separately reviewed row-path exception remains confined to RAM.
Check the fine grid at 0.025 mm. No new source-geometry exception.

Compare an additive In4 COL_15_B bypass between retained contacts at
(82.85, 8.15) and (77.85, 8.25) mm. These bound the four contiguous
obstructions identified above. Reserve clearance around the prospective
GCLK via at (82.775, 8.60) mm. Use ordinary 0.20 mm track, no new holes,
and at most 10 mm of added copper. Verify that the alternate independently
joins its contacts and preserves each original group. The four original
segments stay present in this additive comparison. Any later replacement
requires its own scoped continuity and electrical review.

The In4-only parallel column path exhausts 892 states. Compare a short
In3/In4 alternate on the restored-column input, beginning and ending on
the same In4 contacts. Allow at most two supported outer microvias while
retaining the original traces. Limit the new parallel path to 10 mm.
Verify the original groups and old faces after refill. Carry forward a
path only after checking that it leaves the GCLK capture and hole clear.

The In3/In4 parallel COL_15_B comparison also exhausts 892 states
without a route. The finer SCLK search with the row bypass reaches
the controller group after 188,246 states, but it divides VLED,
ground, USB supply and protected-battery groups. Its driver-side
path also reuses the exact (79.40, 9.70) LAT front stack. Those
paths cannot coexist and the full SCLK proposal is rejected.

Compare SCLK with the verified driver-side LAT recipe present as
real copper. Require the exact pad-centered SCLK capture to pass
together with every existing LAT capture, original group and
retained copper item before searching. This reserves the existing
LAT access during the next search and does not adopt either
rejected full route.

The combined fixed recipes fail capture clearance. The existing
proposed LAT In4 lead d876e5da-a05d-4c6d-bcae-cf7bad0bb0ab blocks
all 315 sampled SCLK positions. Compare replacing only that proposed
lead and its approach stub aadbeeaf-1c87-48ca-9b4c-c43c5d4b51ce.
Keep the remaining exact LAT recipe and exact U1.28 via. Search
ordinary 0.20 mm In4 copper between the real LAT via centers
(83.75, 8.90) and (81.40, 8.799999) mm. The modified recipe must
independently preserve all original groups, attach all proposed
copper, and retain both clock accesses through three fills.

The In4-only proposed LAT lead exchange exhausts 373 states. Also
compare the same real ports on In3/In4 with at most two additional
supported adjacent accesses and all original drill/copper rules.
Keep both proposed clock captures and all original copper outside
the separately scoped ADR0446 exceptions intact.

The In3/In4 exchange also exhausts 373 states. It reaches no usable
transition from the LAT In4 pocket. Compare the same proposed lead
replacement on B/In4/In3, beginning on either existing LAT via face
and permitting at most two new supported adjacent accesses. The SCLK
capture and both LAT via centers stay fixed.

The three-layer exchange exhausts 661 states without connecting the
LAT ports. The sampled fixed position cannot share the two exact
accesses through this lead replacement. Keep the separate endpoint
evidence for future placement comparisons.

## GCLK on the four-open SCLK trial

The finer pad-area screen still finds no usable GCLK capture.
It identifies five exact In4 COL_15_B obstructions near
(82.450, 8.230) mm. Compare an additive alternate between
the existing In4 contacts within that local interval with
the proposed capture reserved. Keep the original column path
and the completed SCLK, gauge and thermistor routes in place.
Any replacement requires a separate full replay and review.

An in-memory separation at the five obstructions leaves one
COL_15_B pad and nine retained conductors in a separate group.
Compare reconnecting that actual group through its existing
contacts, with the exact GCLK capture reserved. Preserve all
other original groups and copper and keep component placement
and rules fixed. A successful trial must restore the original
column topology before a full GCLK bridge is tested.

Three separate GCLK capture locations were compared with clearance
reserved only on the occupied B/In4 via faces. The additive
COL_15_B search included B through In2 and exhausted 25,718,
25,793 and 25,933 states. None restores the column connection
around its proposed GCLK capture. Existing clock and column
copper stays intact on the routed study.

The wider six-layer additive COL_15_B comparison preserves the
same GCLK capture at (82.450, 8.230) mm. The forward graph exhausts
33,692 states. The reverse search reaches its 425,001-state
bound. Neither finds a replacement connection through the
retained column contacts.

The same forward comparison at a 0.0125 mm grid exhausts
132,699 states. It finds no additive route between the same
retained contacts. The original column copper stays intact.

An independent 0.00625 mm local copper and drill scan on the
four-open board with the offset LAT access starts on the actual
U1.29 land. It reaches 2,702 positions on B.Cu, all inside
x = 82.400–82.9875 mm and y = 8.15625–8.525 mm. None reaches
a legal adjacent or through-board transition or the edge of the
local window. The scan keeps the original fanout, conductor
width, clearance and drill spacing in place.

Excluding only the same five `COL_15_B` conductors in the read-only
geometry inventory yields 228 B/In4 transition positions. The
first reached position is (82.450, 8.23125) mm. The conditional
In4 and B.Cu graphs reach the local window boundary. This confirms
where the available exit is situated. Restoring the original blue
column path around that exit remains open.

The geometry-only full-span comparison starts at U1.29 and
targets the existing R5.1, TP6.1 and U3.21 group. With only
the five blue-column segments excluded from obstacle checking,
the 0.05 mm forward search exhausts 6,802 states. The reverse
search reaches its 650,001-state bound. The forward back-copper
component reaches x = 76.750 mm and the sampled reverse
component reaches x = 73.700 mm. Neither search joins the
groups. The board copper remains intact.

The finer geometry inventory reaches x = 76.700 mm on B.Cu.
The closest sampled through-board site is near (76.925, 5.325)
mm. It is blocked by `ROW_01_A` on In3.Cu, `COL_08_G` on
In2.Cu, and `COL_08_B` and `COL_08_R` on In4.Cu. The
independent LAT inventory identifies the same four items at
that site.

The additive blue-column detour was also tested using the
outer endpoints of the five obstructing segments, at
(77.850, 8.250) and (82.950, 8.150) mm. With the finer-screen
GCLK landing reserved at (82.450, 8.23125) mm, the forward
graph exhausts 33,692 states and the reverse search reaches
425,001. Neither produces a detour between those endpoints.

With the four west-side obstructions also excluded from the
geometry model, the 0.025 mm local inventories each reach 70
identical through-board sites. The samples extend from x = 75.400
to 76.950 mm and y = 4.925 to 5.475 mm. There are 1,098 ordered
LAT/GCLK site pairs with a centre separation of at least 0.70 mm.
That checks the clearance between two full 0.50 mm capture pads.
It leaves the two approach paths, both complete clock connections,
and restoration of each affected original connection for a
combined comparison.

The 0.05 mm forward searches that also exclude the four west-side
obstructions reach all six layers and both hit the 650,001-state
bound without joining their module groups. The 0.10 mm searches
exhaust 1,781 LAT and 1,585 GCLK states. Their grids leave both
signals in the original east-side pocket.

Splitting the search at the sampled via centres (75.400, 5.000)
mm for LAT and (76.950, 5.400) mm for GCLK gives an individual
geometry-only approach from U1 to each B.Cu centre. Their copper
overlaps on B.Cu and In4.Cu, and one drill pair is too close.
From the corresponding F.Cu centres, the first module-side
searches each reach the 425,001-state bound. The focused
inner-layer searches west of the opening exhaust 16,275 states
for LAT and 16,254 for GCLK without a join. The separated via
centres therefore do not qualify a paired clock route.

The 0.00625 mm GCLK scan on the two-open 114 × 34 mm input
repeats the 2,702 reachable B.Cu sites with no legal adjacent
or through-board transition. The enlarged lower edge does not
remove the local U1.29 obstructions.

## Clock access on the separate two-open trial

Compare the exact five `COL_15_B` obstructions again in a
disposable copy of the 114 × 34 mm two-open study, with the
recorded GCLK B/In4 landing reserved. Only the five named
obstructions may be omitted in this comparison. Search from
both actual separated pad groups and seek to restore their
entire original topology together. Preserve the selected
outline, existing U1 pose, all other copper, the two USB
joins, the clock pad assignments, and the original electrical
limits. Keep results unselected unless both the original
column group and GCLK can be fully qualified.

Both ends of the 228-site landing pocket attach directly to
U1.29 after the same five temporary omissions. The tested
lands are (82.450, 8.23125) and (82.60625, 8.44375) mm.
The actual separated `COL_15_B` groups each give three initial
opens, with the USB joins intact. The 0.05 mm forward searches
reach 550,001 states at both lands, and the reverse searches
exhaust 124,787 and 124,814 respectively. Keeping the long
blue tail to x = 82.175 mm at the southern landing leaves the
short local bypass open after 136,009 forward and 28,771
reverse states.

A geometry screen using a 0.25 mm B/In4 capture and the same
0.10 mm drill gives the same reachable copper for both clock
nets. The screen leaves all rules and the fabricated-stack
requirements untouched.

On the three-column latch detour trial, a read-only 0.025 mm
GCLK frontier comparison reaches 178 original B.Cu sites.
Excluding only the adjacent diagonal B.Cu `CHARGER_EN2`
segment `1bb5ddf2-0998-45bf-8056-af1ed1a08034` from
(82.025, 8.500) to (83.375, 9.850) mm expands that pocket to
21,436 sites and reaches B.Cu, In4.Cu and In3.Cu. Unlike the five
blue-column exclusions, this comparison needs no column removal
around U1.29. Check the complete GCLK span with only that
diagonal excluded from the geometry model. The charger trace,
charge settings and fail-safe behavior are required in every
actual PCB candidate.

The full 0.05 mm GCLK search with that diagonal excluded
exhausts 5,506 states. It reaches neither the existing module
group nor F.Cu. The two separate charger exclusions therefore
show a shared routing obstacle without establishing either
complete clock route.

The separate 114 × 35 mm latch comparison leaves GCLK as
the only open. Its new parallel path reconnects the charger
group before GCLK work. Recheck the previously isolated
`CHARGER_EN2` diagonal `1bb5ddf2-0998-45bf-8056-af1ed1a08034`
against the actual restored topology in RAM. Compare the
original groups before and after excluding that exact segment
and require every other original conductor to remain attached.
This is a continuity check before any physical successor,
with the existing electrical limits and qualification gates.

The one-open latch comparison retains all charger contacts
after pruning the diagonal as a dangling leaf. Full GCLK
search on that copy exhausts 3,848 states on B.Cu and In4.Cu.
Compare the original five COL_15_B obstructions and the
verified B/In4 GCLK landing together on this input in RAM,
with the complete latch route reserved. The column group
must be restored before considering a GCLK join.

The additional five-column omission and the southern GCLK
landing reach 4,819 states with no join, even with the restored
charger path and original diagonal removed. Identify the
remaining GCLK transition conflicts on the one-open copper
before making another replacement. In parallel, check whether
the driver-side group can reach a perimeter lane while keeping
all original conductors in place.

The one-open U1.29 frontier has no clear full-span transition
at 0.025 mm. The smallest sampled obstruction group still
contains ROW_01_A and all three column-08 traces. The TP6
front top-edge search reaches a 250,001-state bound. The B.Cu
lower-edge search exhausts 34,132 states. With supported
layers available, TP6 reaches (28.150, 33.350) mm on B.Cu
after 11,597 states. Verify that additive lead independently
with the existing USB traces, reference fill and all pad groups.

The TP6 lower-edge lead clears track and drill geometry but
the refill separates part of GND. Reject it until the exact
ground connection can be preserved. The smallest GCLK In4/In3
transition conflict on the one-open trial is the established
SCLK via and adjacent SCLK trace near (79.750, 10.200) mm.
Neither is moved in this comparison.
The lower-edge lead isolates only R5.2 from ground. Compare
an additive local R5.2 return in memory with the TP6 lead
reserved. Use only ordinary 0.20 mm copper and supported
outer captures into an existing grounded pad or filled region.
Require the original ground group and the USB reference fill
through three refills before carrying the lead forward.

On the DRC-matched one-open comparison, screen the two exact
proposed SCLK landing items
`9cd28ee8-32d6-5c64-b812-b1faefb0da71` and
`feeaee5c-576e-5eed-b8b0-6330c56f026f` as conditional
geometry exclusions. They obstruct the sampled GCLK In4/In3
landing near (80.100, 10.175) mm. Seek only a complete
geometry path to the existing driver group. Require the
complete SCLK group and all retained copper before any
route could qualify.

The R5.2 ground repair uses two B/In4 accesses and a short
parallel ground path on In4. With that repair, three refill
checks preserve all original groups and the exact USB reference.
The only additional finding is the unused GCLK track end at
the lower margin. It is replayed as a separate output after the
104-finding one-open checkpoint. The SCLK-exclusion geometry
trial exhausts 4,375 states without reaching the driver group.

Compare the four exact obstructions at the minimum west-side
through-board pocket near (76.950, 5.475) mm with the verified
TP6 lower lead present. Geometry may temporarily exclude
`24c4b894-bba6-548d-b2ac-0726a69bacfd` (ROW_01_A),
`347e585f-8d5a-5eaa-9895-7a6876da08c9` (COL_08_B),
`47e108ad-20ff-5d69-86db-c0d953d8a5a8` (COL_08_G) and
`ff651982-f2ad-58cc-90bf-2df983896897` (COL_08_R).
The complete original row and column groups and electrical
limits remain mandatory for any physical successor.

The conditional west-side search reaches the actual TP6
group after 110,823 states. The roughly 91.8 mm path uses
a full-board drill at (29.450, 6.500) mm to contact In2.
Check the actual KiCad copper, hole spans and three refills
in RAM before attempting restoration of the four groups.
A geometry join alone does not qualify the GCLK connection.

The conditional route passes copper and drill checks and
connects the two GCLK groups on three refills. It also splits
ten ground pads and the APP branch feeding R43, R79 and R80,
in addition to the four intentionally interrupted row and
column groups. Isolate the supply cuts by route section before
attempting to clean up the column topology.

The exact routed copper conflicts only with COL_08_B. Its
otherwise-straight In4 interval must leave a gap between
x = 72.900 and 77.325 mm. The ROW_01_A, COL_08_G and COL_08_R
tracks clear the actual route and should stay in place in the
next comparison. Section refills reproduce the APP split with
the In4 legs, nine ground losses with the eastern B.Cu span
and one ground loss with the module-side B.Cu lead. Locate
those cuts more narrowly with the three untouched tracks present.

The two In4 track segments near the module reproduce the APP
split on their own. Compare a GCLK path that keeps new In4
copper out of x = 29.15–31.35 and y = 13.60–17.00 mm. Only
the exact COL_08_B interval remains conditional. The eastern
bottom-layer ground cuts depend on the combined span, so
check the whole filled ground group after each new route.

The guarded route joins GCLK in memory after 105,627 states
with only COL_08_B temporarily interrupted. Three refills
preserve the full APP branch. Ground still splits. Removing
the B.Cu subsection sampled at x = 70.0–72.5 mm from the
earlier route restores the nine-pad eastern ground group.
Compare that region as a route guard while retaining the
successful APP guard.

With the current conditional approach held, the two blue
column restoration searches exhaust 115,617 and 69,398
states without a join. The next GCLK path must avoid the
long In4 conflict or provide another usable column transition.

The APP and east-ground guarded route reaches GCLK again
after 105,999 states. Three refills retain APP and the R103
ground contact. The nine-pad eastern ground group still
splits. Compare an additive local bridge from the actual
R23.2 ground group while the GCLK geometry is held. Also
compare a full-board restoration of COL_08_B. Bound the
ground comparison to the original copper widths and supported
via types and preserve all other groups after refill.

The R23.2 search on the lower three layers exhausts 30,166
states and reaches the search window boundary. Extend the
ground comparison across all supported layers and more of the
existing ground connections without changing the GCLK route.

The cleaned board without exclusions exhausts 4,353 states
with no GCLK join. On the guarded conditional route, both
full-board blue-column approaches reach the opposite group,
then refill separates U38.3 from its ground group. Preserve
the eastern B.Cu area near the two rejected transitions
while searching again. The charger reference and all its
original contacts remain required.

The larger supported-layer R23.2 comparison reconnects the
eastern ground group after 59,889 states while retaining the
provisional GCLK join. Reserve that exact return in the next
blue-column comparison and check that the two repairs coexist
with the charger reference return, APP supply and retained
copper. Native and independent counts must both reach zero.

If the paired blue-column trial leaves only the U38 ground
branch interrupted, compare a short additive return between
the actual separated ground groups in RAM. Do not change any
charger pin assignment, control limit, or source trace outside
the already recorded candidates. Preserve all existing ground
connections and compare the complete board after every refill.

With the restored eastern ground group reserved, the exact
blue-column detour joins its two original groups. One charger
reference ground connection remains open in that combined
trial. The immediate U38.3 return search exhausts 8,722 states
and reaches the search boundaries. Extend the additive return
comparison along the verified upper margin.

The expanded upper-margin return reaches the main ground
group after 3,972 states. Native and independent counts
both reach zero on the disposable 114 × 35 mm board and
all original pad groups and USB reference copper survive.
Native DRC has the 104 inherited findings and three extra
dangling-end warnings for the unused blue-column tails and
the temporary TP6 perimeter lead. Compare removing only
these unused branches before qualifying the zero-open result.

Removing the unused TP6 perimeter lead and the two temporary
column tails keeps zero opens. Continue cleanup only along
the two dead COL_08_B ends reported by KiCad. Before accepting
each removal, verify every original pad group and retained
conductor through three fresh refills. Stop at a live tap and
preserve its exact copper contact.

The last COL_08_B segment carries a live connection. Keep its
In4 portion from (82.600, 3.750) to the new tap at
(79.833333, 3.750) mm. Trim only the unused end beyond the tap.

## Zero-open routing study

The 114 × 35 mm trial connects U1.29 to the TP6.1 group.
The final tap trim preserves the live column connection and
clears the last dangling warning. The [exact transaction](../../mechanical/review/clock-zero-open-study.json)
retires 17 COL_08_B items and six temporary GCLK items.
It adds 229 conductors, including the blue-column replacement
and two ground returns. The final route retains the R5.2
ground repair, the eastern ground group and the U38 return.

Run the complete replay with KiCad's Python from the repo root.

```sh
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3 tools/check-usb-paired-access-study.py --four-edge --wider-outline --include-latch --latch-column-detours --latch-one-open
```

The checker builds the seven-open source's successors in
`hardware/coupon/rev-a/build/th1-bridge-replay/`. The complete
study is `clock-zero-open-114x35mm.kicad_pcb`. The intermediate
module access has a temporary track-end warning. The last step
removes that lead, tests the exact final DRC ledger and reverses
the transaction to compare the original copper and zone fills.
The saved replay PCB's SHA-256 is
`aac6c5b9a0057837c025463421e7007b93a7233a6b0a74355a02fa0fbdf67bba`.

| CAD check | Selected source | Zero-open study |
| --- | ---: | ---: |
| KiCad unconnected items | 7 | 0 |
| Live pad groups | 195 | 188 |
| Distinct live nets | 188 | 188 |
| Physical opens (groups minus nets) | 7 | 0 |
| Live pads | 1,822 | 1,822 |
| Attached conductors | 20,613 | 22,667 |
| Orphan conductors | 0 | 0 |
| DRC findings | 104 | 104 |

Three refills and a separate comparison of the saved board
preserve every selected group, all 483 component identities
and values, and every pad assignment. Only R45 and R46 change
placement. The USB reference fill is unchanged by the last
routing transaction. The checker compares the complete set of
DRC entries, including their affected items, against the selected
source.

The 92.069 mm of added GCLK track uses six microvias, one buried
core and two full-board drills. The blue-column detour includes
an aligned microvia pair at (54.600, 0.550) mm. The hole audit
also records three close pairs on disjoint spans. These are CAD
results. The controlled stack, drill and plating process,
charger and row-path review, clock timing, USB impedance and
skew, enclosure fit and independent Gate A remain open before
fabrication. The 114 × 33 mm board remains selected.
