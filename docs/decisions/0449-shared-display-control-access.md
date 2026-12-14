<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0449 Shared display-control access comparison

Status: In-memory routing study

Combine the independently verified DISPLAY_CLEAR_OK and HEARTBEAT_SEEN
endpoint recipes on the selected nine-open board. Where both recipes
specify the same copper UUID, require exact row equality and install it
once. Check full designed captures, physical drill clearance, old copper
and pad-group continuity, and both real port contacts on each net after
three independent zone fills. Retain the existing footprints and stack.

The comparison determines whether both endpoint pairs can be reserved
for bridge searches. The selected board and all closure requirements
continue to apply.

The two recipes share 19 identical rows. Their union has 46 copper
items, with no cross-net designed copper collision. Three independent
fills preserve all 197 original pad groups and 20,245 original copper
items with nine native and nine physical opens. The front faces attach
at (13.25, 2.20) and (103.40, 20.50) mm for clear and (10.25, 2.20)
and (112.80, 25.60) mm for seen.

Repeat the endpoint check with
`tools/check-restored-column-routing.py --display-control-endpoints`
using KiCad's Python interpreter. It verifies the 21 outer microvias,
five offset core vias, copper signatures and actual port contacts.

With both pairs reserved, compare a clear bridge from the controller
side toward U50.2 using the surface backbone and 1 mm interior-leg
limit of ADR 0434. Preserve both access recipes and check both original
supply groups at each previously measured cut after refill.

The controller-side comparison exhausts 1,147,789 states. The endpoint
input retains all original groups, zero orphan copper, the original
plane faces and nine matching opens. No bridge is added.

Compare the forward direction with a reservation at X70.5–75.2 mm and
Y29 mm to the lower edge. Keep new In3/In4 track and via clearance
envelopes out of that window, where earlier clear exchanges cut the
USB supply and protected-battery paths. Surface routing through the
window remains available. Still require actual filled-plane continuity.

The reserved-window forward comparison reaches the two-million-state
bound without a join. The restored board retains nine native and physical
opens and all original groups and copper. The bound leaves paths
unexplored.

Also compare the reserved-window search with an interior-leg ceiling
of 2 mm, including the exact endpoint leads. This tests whether a
slightly longer local jog unlocks a surface path outside the reserved
supply window. Retain the 180 mm signal and ten outer or six offset core
via ceilings, the original plane witnesses, and full clearance and
continuity acceptance.

The reserved-window reverse comparison with 2 mm legs exhausts
1,280,461 states. It returns to the nine-open input with every original
group and original plane face preserved.

For outline sensitivity, compare the forward reserved-window search
with the long lower edge moved from Y32.50 to Y34.00 mm in memory.
Keep the 114 mm length, all component and copper coordinates, existing
fill outlines, and the current routing limits. This tests access to a
new strip along the long edge. It does not establish a reference plane
for the strip or enclosure fit. ADR 0033 still governs the selected
114 × 32.5 mm outline.

Compare the same 1.50 mm increase at the USB/component end, yielding
115.50 × 32.50 mm with the connector still fixed. This isolates the
routing benefit of the added end strip. Before any adoption, the
connector opening and board relief would need a separate fit review.

| PCB outline | Total length allowance inside 118 mm | Total width allowance inside 35 mm |
| --- | ---: | ---: |
| 114 × 32.50 mm | 4.00 mm | 2.50 mm |
| 114 × 33.00 mm | 4.00 mm | 2.00 mm |
| 114 × 34.00 mm | 4.00 mm | 1.00 mm |
| 115.50 × 32.50 mm | 2.50 mm | 2.50 mm |

These are nominal differences before case walls and tolerances. Both
outline variants leave the U1 clock pad escape geometry unchanged.

The 114 × 34 mm outline finds a DISPLAY_CLEAR_OK path after 882,417
states. Its rear trace reaches centerline Y32.20 mm, where the original
edge would leave only 0.20 mm from the edge of a 0.20 mm trace. The
bridge adds approximately 147.18 mm of signal copper in 168 tracks,
nine outer microvias and one offset core, within the bridge limits.
Refill disconnects 24 pads from the PAIR04.1 ground group. Reject the
candidate. The comparison rolls back to nine
native and physical opens with the original copper and plane faces
preserved.

Reconstruct the rejected geometry on a 114 × 33 mm outline to test the
smaller edge allowance. Then omit only the proposed In2 segment from
(38.35, 20.40) to (39.35, 20.40) mm in a separate diagnostic fill.
This isolates a likely ground cut near the disconnected group. The
diagnostic route may be open. All original conductors and parts are
retained in both comparisons.

The 114 × 33 mm reconstruction joins the signal with 0.60 mm minimum
edge clearance on the additions and passing geometric copper and drill
screens. KiCad reports 11 opens and the independent pad count reports
10. The ground split loses 24 pads and six original copper items from
their prior group, with three orphan conductors overall. Omitting the
single In2 segment reopens the signal and leaves the ground split
intact. The ground interruption therefore requires a wider diagnostic.

Omitting the offset core alone, the proposed upper crossover, or the
proposed lower pocket separately leaves the same split. Compare omission
of the new front and rear trace sets in separate RAM fills. If either
restores the group, bisect that set in X to identify a local replacement
window. The existing board copper stays fixed.

Omitting the rear traces with any endpoint west of X56 mm restores
every original group. Omitting the front traces or the eastern rear
traces leaves the 24-pad split. The successful omission opens the
signal and leaves five orphan conductors in the diagnostic board.
Bisect the western rear trace set to locate the remaining cut.

The western test set contains 26 tracks. Omitting either 13-track half
leaves a ground split, with 21 and 24 pads disconnected, respectively.
This points to a combined effect across both halves. Continue with
smaller omission groups while retaining every original item.

The 115.5 × 32.5 mm length comparison reaches the two-million-state
bound without a join. Its input retains nine native and physical opens,
all original groups and the original plane faces.

As a separate comparison, try an additive ground return on the
114 × 33 mm rejected signal input. Use only witnessed pad, conductor or
filled-polygon contacts from the actual split ground groups, ordinary
0.20 mm tracks and at most two existing-process B/In4 microvias. Keep
the signal path and original copper in place. Cap the return at 15 mm
and require eight matching opens, all original groups and faces, and
zero orphans before further review. Case fit and ground-return quality
still require separate checks.

Two searches join the separate ground pad branches through 5.63 mm of
new tracks and three microvias total. All 197 original ground pads join,
and the independent pad count reaches eight. KiCad still counts nine
opens because an original two-via In4 ground jumper is orphaned. Keep
both returns and compare reattaching this exact jumper from its original
via at (34.9495, 30.53171) mm to witnessed ground copper. Use at most two
more B/In4 microvias and keep the total ground return under 15 mm. The
candidate remains unselected.

The jumper reattaches through 0.87 mm of new ground track and one more
microvia. The complete return uses 6.50 mm of track and four microvias.
Three fills of the 114 × 33 mm candidate preserve all 197 old groups
and 20,245 original copper items, with eight matching opens and no
orphans. Full KiCad DRC reproduces all 104 inherited findings and adds
three dangling-via warnings on proposed front endpoint accesses at
(103.40, 20.50), (10.25, 2.20), and (112.80, 25.60) mm.

Compare removing those three proposed via rows only. Keep every original
item and the rest of the candidate. Recheck both signal groups, all
original copper, all filled-plane witnesses, and the complete DRC ledger.

The first trim retains eight matching opens. DRC then identifies the
next unused item on each of the same three branches. Compare omitting
the remaining unjoined heartbeat-access additions and the newly dangling
clear trace. Keep the original heartbeat copper and the shared return.

The final trim removes two more DRC-identified proposed items from
the unused clear branch. The [220-item replay plan](../../mechanical/review/wider-clear-routing-study.json)
closes DISPLAY_CLEAR_OK on the 114 × 33 mm outline. Three fills
preserve all 197 original pad groups and all 20,245 original copper
items with no orphans. KiCad and the independent pad count both give
eight opens. A full KiCad DRC comparison matches every one of the
104 inherited findings and adds none. Run
`tools/check-restored-column-routing.py --wider-clear-study` with
KiCad's Python interpreter to repeat the geometry and connectivity checks.

The study keeps the 114 mm length and extends just the lower long edge
by 0.50 mm. The existing case envelope allows 2 mm total across the
short dimension before walls and tolerances. Fit, the electrical return
review and board selection remain open under ADR 0033. The selected
114 × 32.50 mm board still has nine opens.
