<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0453 Compare the coupled USB resistor escape

Date: 2026-12-15

A wider comparison of R45 offsets and orientations on the seven-open
board finds 4,056 poses. Only the original pose clears foreign copper
and preserves the existing pad contact. An In3/In4/B search between
the original obstruction's two endpoints exhausts 12,515 states.
Extending the endpoints to the existing USB_DN_MCU vias at
(42.25, 9.75) and (47.35, 8.90) mm finds an 8.01 mm alternate with
two microvias. As an additive path it splits one APP pad and leaves
orphan copper after refill.

Compare this alternate in memory with only the contiguous original
In4 track interval between those vias omitted. Retain both original
vias, the B-side resistor contact, all other source copper and every
existing pad group. Check the combined R45.2 and R46.2 capture geometry
and native refills. An access result does not resolve the controlled
stack, coupled routing, reference plane or signal-integrity requirements.

Both captures pass the copper and hole checks on the replacement input.
All three refills show the same APP split at R80.1 and its five original
conductors, with eight matching opens and zero orphan copper. Compare
an additive return from that actual R80.1 group on B/In4. Keep every
original supply item and setting. Bound the repair to 15 mm and two
supported outer microvias, with all original pad groups and the scoped
USB replacement required after refill.

The additive R80 repair exhausts 2,373 states. Prefix refills preserve
R80.1 through the first 29 bypass items and lose it when the In4
segment from (48.050, 9.575) to (48.050, 9.325) mm is added. Compare
a wider via-to-via route that reserves this location in addition to
both resistor capture envelopes. Preservation of the full source
groups remains the acceptance check.

The R80 location reservation exhausts 57,001 forward and 1,501 reverse
states. Compare a final R80 return using In2–B, up to two additional
outer microvias and one established offset core within the same 15 mm
return budget. Preserve the isolated group's earlier conductors as
well as the complete supply group on the original board.

The inner R80 return exhausts 3,696 states. Narrower cut-location
reservations in the USB bypass comparison exhaust 57,031 and 57,021
states. No original conductor or power setting changes.

The finer 0.025 mm R80 return exhausts 14,850 states with 1,713 source
and 4,005 target samples. The eight-open USB trial still has the
original R80 branch disconnected. The selected board reproduces seven
opens, all 104 inherited DRC findings, and an exact inverse.

Terminating directly at the existing R45.1 pad contact also exhausts
the guarded forward and reverse searches. Screen a short relocation
around the original R45 pose, conditional on replacing only its
existing rear pad-1 tail. Keep the MCU-side via, the In4 conductor,
the footprint, both pad nets and the partner resistor fixed. Require
clear lands, courtyards, a real pad-1 connection to the retained via,
and a fully clear pad-2 capture. This is a geometry inventory. No
original copper is removed for the comparison.

The conditional screen evaluates 6,936 poses. It finds no pose that
retains the pad-1 lead, clears the surrounding copper and provides a
usable pad-2 capture with the existing In4 trace in place.

The earlier bypass search retains only one route history at each
grid point. Compare a search that keeps separate histories for each
via count at the same point. This can recover a candidate path if
the cheaper arrival used more vias. Keep the existing plane cut and
both resistor captures reserved. Require the same full refill checks.

The via-count comparison exhausts 249,475 states without finding
an alternate. The selected USB and power copper remains intact.

On the four-open SCLK trial, the same USB escape clears the new
copper. It still disconnects R80.1 and its five retained conductors.
An actual In4 APP path runs from the branch via near
(48.435, 9.943) mm to original copper near (47.725, 9.400) mm.
Compare replacement of only the proposed USB_DN_MCU tail while
reserving that path and keeping both data captures. Require all
original groups and copper through refill. Controlled stack and
paired electrical review remain required.

## Paired relocation trial

The owner authorized comparing R45 and R46 at new positions in a
separate trial. Keep the exact resistors, footprints, pad numbers and
nets. Start with both at their existing orientation and relative
spacing. Compare local moves with only the two rear pad-1 tails
removed in memory. The retained MCU-side contacts are at
(47.350, 8.900) and (49.750, 8.250) mm. Preserve the rest of both
MCU nets, the R80 supply branch and all earlier groups and retained
copper. Require both revised links, both data captures, the native
hole and clearance checks, and the full refill comparison. For a
complete data-pair route, verify both joins together and review
their differential geometry against the controlled stack.

The placed pair has capture candidates, but the original R45
rear contact is confined to a 212-point pocket in the 0.05 mm
search. No sampled pair had both revised rear leads. Compare
moving only the original USB_DN_MCU endpoint via at
(47.350, 8.900) mm together with its already scoped rear tail.
Start the replacement at the exact retained In4 conductor tip
and restore the new R45.1 contact with an established B/In4
via. Keep the R46 MCU-side via and all APP copper in place.

The paired relocation found a usable layout at (47.250, 10.050) mm
for R45 and (47.750, 6.650) mm for R46, with both at the original
180° orientation. The replacement R45 MCU-side lead avoids two
measured In4 APP fill paths. Both MCU-side nets retain their prior
pad groups, including the R80 supply branch on its original copper.
Only the two recorded rear tails and the R45 B/In4 via are retired.
The original R46 via remains in service.

The trial without temporary data vias has four opens by both counts,
zero orphan copper, and the same 104 DRC findings through three
refills. Adding the trial data vias at (47.000, 10.300) mm for R45.2
and (47.250, 6.650) mm for R46.2 adds only the two expected
dangling-via findings. Both data nets remain open. The separate
connector-side screen found 61 possible B/In4 captures on U32.2 and
693 on U32.6. Those are individual launch choices and require a
joint route and verification.

On the verified placement, the source-side B/In4/In3 comparison
exhausts 22,626 states for D+ and 189 for D−. The D− route reaches
only a small pocket around R45. A 0.0125 mm screen with the
temporary vias removed finds nine alternate R45 rear launches.
None reaches In3 through either an aligned or an offset microvia.
The wider position and rotation comparisons likewise find no R45
pose in the sampled data corridor that also reaches the retained
MCU-side group under the plane guards, including when starting
from multiple actual contacts on that group.

A wider six-layer search reaches both D+ pads, but the candidate
splits the APP, USB and protected-battery supplies. Local additive
returns restore the APP and C50/C51 branches in individual trials.
Replaying both returns still leaves the original R78 and
protected-battery groups split. Moving the proposed D+ copper
around the measured lower-edge interruptions also leaves supply
splits. Keep these comparison boards unselected. The verified
paired-resistor trial still has four opens.

The finer paired-resistor comparison retains every geometrically
clear launch at each 0.05 mm placement and tests all four cardinal
R45 orientations. A total of 3,061 paired positions clear the
data-corridor and R46 screens. None reaches a real R45.1 land
edge from the retained MCU copper within this routing window.
Removing the temporary power-plane reservation also leaves
the 0° and 180° placement sets without an MCU-side path.
This comparison removes no original power copper.

Both D+ searches biased toward the upper and middle board reached
their 1,100,001-state bounds. A local D+ detour that excludes both
lower-edge supply regions exhausted 169,215 states. These searches
found no route that could enter the refill comparison.

Extending the R45 placement search to use the full board height
exposes a new route family near the top edge. The first native
clearance check rejected its In2 segment because the obstacle
window had excluded an existing GND via at (42.950, 1.300) mm.
The full-window comparison must include that via and the other
top-edge copper before testing supply continuity through refill.

The read-only front placement comparison screens 63,488 R45 poses.
It finds 7,020 poses with front-side clearances and both local
F/In1 captures. The separate 0.05 mm surface search finds no
legal route from any of their sampled data-land edges to the
front corridor at x = 55 mm. No front placement is selected.

A separate front-side R45 comparison keeps the same part and land
assignments, keeps R46 at its verified trial position, and preserves
the original MCU-side trace tip. Verify access through supported
adjacent F/In1 and In1/In2 study vias. Both data nets, all existing
power groups, and the earlier design-rule ledger must pass together
before any selection. The new stack geometry remains subject to
fabricator qualification.

Of the front placements, 6,650 clear both aligned transitions to
In2, and ten also reach both the retained MCU-side copper and
the sampled data corridor in separate searches. Three subsequent
MCU-side routes pass the native copper and hole checks. Each
leaves seven opens through three refills because it splits the
original APP and USB groups. The only new DRC findings are the
two temporary data launches. The APP interruption first occurs on
the In4 segment from (44.800, 10.350) to (43.450, 11.700) mm.
The USB interruption first occurs on the In3 segment from
(39.800, 11.950) to (39.800, 11.050) mm. The front placement
remains an unselected comparison.

A D+ search on the verified rear placement reserves sampled
copper paths between 228 original contacts across 44 polygons
on the affected APP, USB and protected-battery zones. It exhausts
1,055,551 states without connecting R46.2 to U32.2. All three
pre-existing supplies remain intact on the verified four-open trial.

Reusing the verified MCU-side In4 prefix through (45.250, 9.750)
mm and reserving the mapped APP and USB paths yields a front
placement at (39.500, 7.100) mm, rotated 90°. R46 stays at
(47.750, 6.650) mm. Three native refills preserve all earlier
groups and original faces with four opens and zero orphan copper.
The exact DRC difference is the two temporary data launches.
The front [access recipe](../../mechanical/review/usb-front-r45-access-study.json)
retains the original MCU-side trace tip and leaves both complete
data routes for the combined comparison.

On that front-side trial, the first D− route to midboard cut
the APP fill. Reserving its measured supply paths exposed a
separate In2 interruption that isolated R95.2. The corrected
[escape](../../mechanical/review/usb-front-dminus-midboard-study.json)
also reserves the actual R95 ground path. It reaches B.Cu at
(55.000, 18.500) mm and preserves all earlier groups with four
opens and zero orphans through three native refills. The D−
track end and the D+ launch account for the two additional
findings on this temporary access board.

The [D+ extension](../../mechanical/review/usb-front-dplus-midboard-study.json)
reaches (55.000, 8.900) mm on In4 with the D− extension in place.
Both escapes preserve all earlier groups through three refills
at four opens. The two temporary USB track ends are the only
additional findings before the offset latch access is included.
The full data connections and the paired electrical review remain
open.

## Lower-edge feasibility

The selected study outline is 114 × 33 mm. Clearance screening
on the front-R45 trial reaches its existing lower edge from
all four data terminals. The B.Cu centres are (32.800, 32.250) mm
for R46.2, (33.850, 32.250) mm for R45.2,
(100.350, 32.250) mm for U32.2, and (98.350, 32.250) mm
for U32.6. These are individual paths. Refill of the first
R45 approach interrupts a ground branch. The U32.6 approach
preserves all earlier groups.

Between the edge contacts, existing B.Cu reaches y = 32.400 mm.
Two 0.20 mm tracks with a 0.20 mm gap, 0.20 mm clearance
from existing copper, and the 0.50 mm edge clearance require
a lower edge at y = 33.700 mm or farther. This is a clearance
envelope for the straight span. It assumes the existing zone
outlines stay fixed and does not establish a USB reference
path or verify all four approaches together.

Both [U32 edge approaches](../../mechanical/review/usb-u32-lower-edge-access-study.json)
replay together through three refills at four opens. All existing
groups and retained original copper survive, with zero orphan
copper. The first two resistor approaches interrupt the same
B.Cu ground region near (34.100, 31.400) mm. Reserving that
region is part of the next approach comparison. Clearance
checks of the proposed straight spans and four turns find
no overlap with the existing back copper or with each other.
The outline and reference path remain subjects for the
separate comparison.

The [R45 edge approach](../../mechanical/review/usb-r45-lower-edge-access-study.json)
reaches (45.000, 32.250) mm on B.Cu. An additive return to
In2 reconnects eight original ground conductors. A second
return reconnects R5.2 and R103.2. The verified combination
with both U32 leads reproduces four opens, all earlier groups
and zero orphan copper through three refills. The two unused
provisional R45 launch vias are omitted from this comparison.
The three USB edge track tips and the temporary R46 capture
are its only additional findings.

The [R46 edge approach](../../mechanical/review/usb-r46-lower-edge-access-study.json)
reaches (32.000, 32.250) mm on B.Cu. An additive APP return
restores the original supply group interrupted by the first R46
route. The existing R46 launch via is required to connect that
approach to its pad. With all four approaches and the offset
latch capture in place, three refills preserve all 192 original
pad groups, all retained original copper and both via-face
inventories. Native and independent counts agree at four opens,
with zero orphan copper. The exact 104 inherited DRC findings
are joined by four USB track-tip findings and one latch via-face
finding. The variant with the temporary access copper omitted
has exactly the 104 inherited findings. Both variants reverse
to the original copper and filled zones.

At the verified endpoint coordinates, the proposed straight back
copper spans at y = 32.700 mm and y = 33.100 mm and their four
turns clear existing track and pad copper and each other. A
separate straight-span scan on all six layers found obstructions
for both nets at every 0.025 mm sample from y = 31.500 mm to
y = 32.400 mm, the largest legal centre coordinate on this
outline for a 0.20 mm trace. The two proposed spans themselves
have a 15.80 mm difference in planar centreline length, including
their turns. Plane continuity and end-to-end mismatch still
require review before the geometry can support selection.

A separate 0.05 mm lower-band search on the 114 × 33 mm board
finds D+ paths from both directions with the measured four
endpoints in place. Both interrupt the original battery connection
from J2.1 to C53.1 and U41.2/U41.3. Prefix refills locate the
first interruption on the In4.Cu span from (32.950, 32.200) to
(38.950, 32.200) mm. Reserving that local copper moves the first
interruption to the separate In4.Cu approach between
(71.950, 31.400) and (72.500, 30.850) mm. The route found with
both local reservations still interrupts the battery group and
also divides the original USB supply on In3.Cu between
(71.850, 30.300) and (73.900, 30.300) mm. No such route entered
the verified four-open trial.

Independent replay confirms that the first detours connect D+ but
lose three original battery pads and nine conductors, leaving four
opens. The detour around the continuous measured battery witness
still loses that branch and divides the USB supply, leaving five
opens by both counts.

With the measured battery and USB supply paths reserved together,
the lower-band D+ searches exhaust 309,277 states forward
and 314,358 in reverse. A wider fixed-outline window from
y = 21.000 to 32.400 mm, biased toward the front copper, exhausts
392,566 states for D+ and 351,438 for D− without a join.
The original supplies remain intact in the four-open trial.

## Length-balanced edge envelope

The four verified approaches contain 54.755 mm of D+ and
55.927 mm of D− planar track. The original straight edge
spans would produce respective totals of 124.805 mm and
110.177 mm. These measurements start at the track terminations
on the lands and exclude distance through vias, pad propagation
and the MCU-side routes.

A [projected single return](../../mechanical/review/usb-lower-edge-single-return-envelope.json)
leaves R45's edge tip at y = 32.250 mm, turns at x = 37.685584 mm,
and rejoins the long D− span at y = 32.700 mm. D+ stays at
y = 33.100 mm across the common span. This brings both projected
lengths to 124.805 mm while maintaining 0.400 mm centre
separation along the common horizontal section. The two return
legs have 0.450 mm centre separation. The geometry clears the
existing back-copper tracks and pads and touches only the four
intended same-net track tips. It requires the same projected
minimum lower edge at y = 33.700 mm as the straight trial.

A separate 30-turn serpentine also fits in the 34 mm envelope,
but its projected centre separation varies from 0.400 to
1.050 mm. The single-return envelope is the comparison to replay.
The existing filled zones do not cover the projection of either
single-return span. There is also no existing In4 ground zone
within the sampled lower 4 mm across the common span. Plane
extension, impedance, electrical skew and full through-refill
preservation remain open. The replay adds no copper and leaves
the actual outline at 114 × 33 mm.

On the hypothetical 34 mm outline, a projected In4 reference
rectangle from x = 31.500 to 100.850 mm and y = 32.600 to
33.500 mm meets the 0.20 mm clearance to existing foreign
tracks and pads. Moving its upper edge to y = 32.575 mm would
interfere with four `+BAT_GAUGE_SW` conductors. The rectangle's
upper edge aligns with the upper copper edge of D− on the
common span. The D− length return at y = 32.250 mm lies
outside the rectangle. No ground stitches or filled reference
extension were added or qualified.

## Reference access comparison

The four local extensions recorded in the
[reference access study](../../mechanical/review/usb-lower-edge-reference-access-study.json)
clear existing In4 tracks and pads at an upper edge of y = 32.150 mm.
Together with the main rectangle, they cover the projected
centreline from each verified USB tip, including the D− return.
The rectangles are geometry for the proposed outline.

Of 39 sampled direct bonds from the live In4 ground group,
16 clear track and pad copper. All are near the west end.
The offset In2/In3/In4 scan finds 159 ground-bond candidates,
with no direct candidate between x = 57.750 and 82.250 mm.
The lateral In3 scan reaches that span from the ends of the
existing In2 ground fill. Its representative midspan bond
uses an 11.985 mm In3 lead from (82.500, 31.700) mm to
(70.950, 32.750) mm. The sampled B/In4 route from the current
back-copper ground fill produces no bond in that middle span.

Seven representative bonds pass the copper and hole screen
together. Refill reveals a protected-battery interruption at
the direct west bond from (34.550, 31.400) mm to
(34.550, 32.625) mm on In4. That bond alone disconnects three
original battery pads and nine conductors. Omitting it leaves
six offset bonds, with all 35 new copper items attached to
ground and four native and independently counted opens through
three refills. All original groups and conductors survive,
with zero orphan copper. These refills use the 33 mm outline
and only the bond copper. The reference fill, new USB spans
and enlarged-outline DRC remain unverified.

Replay the six-bond comparison with
`tools/check-usb-paired-access-study.py --four-edge --include-latch --reference-access`.
The check verifies the projected strip against the original
track and pad copper, verifies that all six full In4 captures
land inside it, and refills only the bonds in memory. The
base routing study reproduces 104 inherited findings, with
the four USB tips and optional latch adding five temporary
dangling findings.

A frozen-fill sensitivity comparison conservatively subtracts
rectangular clearance margins around the projected In4 reference
from existing foreign fill. At the recorded 0.20 mm zone
clearance, the screen removes 0.271 mm² of protected-battery
fill while preserving all connections. The 0.395 mm sample
still preserves the branch. At 0.400 mm, the R46-side
reference patch alone disconnects C53.1 and U41.2/U41.3 and
their nine original conductors. Narrowing that patch from
0.600 to 0.200 mm around the full track width does not recover
the branch at that assumed margin. This identifies the fill
region to verify on the larger-outline trial. The comparison
does not generate a new zone fill.

The combined sensitivity check first refills the six candidate
ground bonds on the current outline, then subtracts the projected
reference margins from the resulting In4 fill. At 0.200, 0.350 and
0.395 mm, the rectangular reference model preserves four matching
opens, all 35 ground copper items and every original connection.
At 0.400 mm it again separates C53.1 and U41.2/U41.3 and nine
conductors. A rounded R46 patch with 0.025 mm overhang around
the projected track preserves the branch at 0.200 and 0.350 mm
but separates it at 0.395 mm. Keep the rectangular geometry for
the larger-outline reconstruction. The combined check approximates
the fill change and uses the original outline throughout.

A second combined model applies a geometric minimum-width
filter using the protected-battery zone's existing 0.200 mm
minimum. With the original reference rectangles, it preserves
all groups at the recorded 0.200 mm clearance and loses the
same battery branch at an assumed 0.225 mm margin. This
model identifies a small clearance sensitivity at the original
fill neck. It remains separate from KiCad's native zone refill.

A 0.005 mm sweep brackets that modeled cutoff between 0.210 mm
with the original branch intact and 0.215 mm with the branch
separated. A rectangular patch narrowed to 0.250 mm and a rounded
patch matching the projected track edge each preserve the branch
at 0.200 mm and lose it at 0.225 mm. The rounded patch with
0.025 mm overhang loses the branch even at 0.200 mm after the
width filter. These results keep the original projected rectangles
as the larger-outline trial input and flag the R46 fill for
inspection during native refill.

### Native fill clipped to the present outline

KiCad 10.0.6 fills the projected reference patches in memory
on the 33 mm outline, with the six ground bonds present. The
existing edge clearance clips the fill at y = 32.4995 mm.
The four clipped polygons have no direct contact to the live
ground copper. The proposed long USB spans lie outside this
refill comparison.

With the reference at priority 11 and the original battery
zone at priority 10, the nominal 0.200 mm clearance preserves
all original groups through three refills. The 0.205 mm
sample also preserves them, and the 0.210 mm sample cuts the
protected-battery branch. The R46 patch alone reproduces the
cut at 0.210 mm. Leaving out only that patch preserves the
branch through the sampled 0.250 mm clearance.

With the battery zone's priority held at 10, an In4 reference
at priority 9 preserves all original groups at 0.200, 0.225
and 0.250 mm. At 0.225 mm the clipped fill covers all sampled
USB track centreline within the reachable part of the current
outline and preserves all original groups through three tracked
refills. Coverage falls from 7.814 mm to 5.892 mm on D− at
0.250 mm. The lower priority is the starting configuration
for the projected reference in the separate outline trial.
The native stress check applies no change to the accepted
zone priorities or clearance rules.

## Separate 114 × 34 mm routing comparison

The owner confirmed that the enclosure will be designed after
the PCB. Use a disposable routing copy to test the effect of
moving just the lower edge to y = 34 mm. The tracked 114 × 33 mm
outline remains the selected source. Combine the recorded USB
spans, six reference bonds and projected In4 ground zone, using
the existing 0.20 mm clearance and reference priority 9 below
the unchanged battery zone at priority 10. Preserve all original
parts, conductor items, pad groups, original zone declarations and
electrical settings. Compare the outline by itself, the two data
joins, and the grounded reference together. The complete routing
comparison requires matching native and physical opens, no orphans,
all original conductors attached, and exact inherited DRC.
Electrical skew, reference continuity, USB impedance, controlled
stack, enclosure fit and independent Gate A apply before selection
or release as appropriate.

The outline-only control remains at four opens. Adding both
data spans joins R46.2 to U32.2 and R45.2 to U32.6, leaving
two opens. The complete data and reference trial retains both
joins through three refills. It preserves all 192 prior pad
groups and every original conductor, including the charger,
protected-battery, APP and USB supply connections. There is zero
orphan copper. All 35 new ground conductors attach to the live
ground group, and a single 66.486 mm² In4 reference polygon
contains every sampled projected USB track centreline.

The combined trial reproduces the exact 104 inherited DRC
findings, with no additions. Reversing the outline, 42 new
conductors and one reference zone restores the original copper,
fixed board declarations and filled zones. Replay with
`tools/check-usb-paired-access-study.py --four-edge --wider-outline`.
The remaining opens in this unselected routing study are
`LED_LAT` and `LED_GCLK`. The 114 × 33 mm board remains selected.

## Midboard-to-connector comparison

The two resistor-side midboard leads coexist with both lower-edge
U32 leads on the existing outline. The midpoint lead tips are
(55.000, 8.900) mm on In4.Cu for D+ and (55.000, 18.500) mm
on B.Cu for D−. The U32 tips remain at (100.350, 32.250) mm
and (98.350, 32.250) mm respectively, both on B.Cu.
Three refills preserve all prior groups, retained conductors,
and original via-face contacts with four matching opens and zero
orphan copper. The only additional DRC findings are the four USB
track tips and, when included, the offset latch capture.
The replay omitting the open access copper retains exactly the
104 inherited findings. Both variants reverse to the original
copper, filled zones and board structure.

The forward hybrid searches with the measured supply reservations
each reach the 425,001-state bound. In reverse, with the continuous
battery witness reserved, both nets find geometric joins.
Independent refill gives five opens for D+ after the original USB
and battery groups split. D− also breaks ground, gives seven
native and six independently counted opens, and leaves three
orphan conductors. Both routes are rejected.

Prefix refills locate the first D+ cuts on In3.Cu from
(68.500, 30.100) to (69.500, 31.100) mm for the USB supply
and on In4.Cu from (74.400, 30.950) to (74.850, 31.400) mm
for the battery branch. The first D− cuts occur along B.Cu from
(56.450, 20.100) to (58.350, 22.000) mm for ground, along
In3.Cu from (72.050, 30.150) to (72.100, 30.200) mm for the
USB supply, and along In4.Cu from (74.450, 30.950) to
(74.550, 31.050) mm for the battery branch.

The two rejected routes also overlap each other on In2.Cu,
In3.Cu and In4.Cu. Separate joins through these corridors
do not establish a viable pair.

With the new interruption witnesses reserved and the search
window extended to x = 113.300 mm, the reverse searches exhaust
258,394 states for D+ and 262,896 for D−. Neither finds a join.

Allowing an additional In1 crossing within x = 64.000–79.000 mm
and y = 28.000–32.400 mm leaves the other reservations intact.
The reverse comparisons exhaust 260,145 D+ and 264,651 D−
states. Neither reaches a join on the current outline.
