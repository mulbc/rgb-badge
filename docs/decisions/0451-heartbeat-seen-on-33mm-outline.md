<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0451 Close HEARTBEAT_SEEN on the 33 mm outline

Date: 2026-12-14

Use the controller-side heartbeat route once the saved replay and inverse
checks pass. The longer local inner legs let the route join U49.3 and U50.6
without the extra ground return needed by the forward candidate. Keep the
outline, parts, eight-open copper, case targets and electrical requirements.

The route and its endpoint accesses add 148 conductors, including eight
outer microvias and two supported offset cores. The new tracks total
154.59 mm, including endpoint access. Three refills retain all 196 source
groups and 20,465 source conductors. The KiCad and physical counts both
reach seven, with no orphans and the exact 104 inherited DRC findings.
Gate A and physical enclosure fit remain pending.

The [saved checkpoint](../../hardware/coupon/rev-a/staging/led-seen-routing-trial-114x33mm.kicad_pcb)
has SHA-256 `10d9ed42b51431f3561c1f07e6cfeae918063c2fef2ba94bf7032a078b9696d0`.
Three inverse refills restore every earlier zone polygon and reproduce
the eight-open board bytes after restoring its original copper order.
The [replay plan](../../mechanical/review/seen-33mm-routing-plan.json)
is verified with `tools/check-clear-33mm-routing.py --seen` under
KiCad's Python.

For the next SCLK comparison, recheck the previously audited restored
column recipe and the exact U1.28 pad-centered B/In4 capture against the
seven-open board. Keep the prior three named column-related conductor
exceptions and apply no further source retirement. Require all seven-open
groups and remaining copper, including both display-control routes, to
survive before searching from the physical SCLK capture.

The original-resolution SCLK comparison retains every seven-open group
and exhausts 8,261 states. Compare 0.025 mm sampling from the same
capture, with an In2 preference and the same scoped recipe.

The fine forward search exhausts 32,262 states, again preserving seven
opens and every required group and conductor on rollback. Compare the
fine search in reverse, starting from the attached controller group and
keeping the physical driver capture as the destination.

The fine reverse search reaches its 750,000-state bound. It leaves
unexplored paths and returns to the seven-open input with the earlier
routes intact.

Rebasing the scoped row alternate from ADR 0446 produces an SCLK path
in 124,811 states with the lower-edge USB and battery window reserved.
It disconnects 33 VLED pads and uses 32 SCLK vias including the initial
capture. The trial is rejected. Compare the same input with a surface
preference, up to 2 mm of consecutive inner-layer travel and at most
ten further outer microvias and six offset cores during search.

The bounded comparison exhausts 31,880 states. It preserves the
seven-open input and leaves the shared clock bridge unfinished.

Two distinct mapped SCLK captures at (83.125, 8.950) and (83.000, 8.800)
mm also preserve every source group on the restored-column input.
Their forward searches each exhaust the same 8,261-state corridor.

Prefix refills of the rejected 124,811-state candidate preserve the
VLED group with 48 bridge items and lose it after adding the In1
segment from (41.675, 31.675) to (41.300, 31.300) mm. Reserve this
location in addition to the lower-edge supply window. Apply both
reservations to every grid step and layer transition, including those
accepted by the coarse clearance mask. The earlier experimental
router applied the window to exact-shape checks and via candidates,
which could leave coarse planar steps outside its guard.

The corrected guard finds a different route after 129,136 states.
Refill still cuts VLED. Compare the new prefix separately to locate
the next cut. In parallel, test a short additive VLED reconnection
between actual filled-plane witnesses. Keep the existing power copper
and settings, use at most two supported outer accesses, and bound the
comparison to 10 mm. This only checks continuity. Any such power-path
change would still require the existing electrical review before selection.

The next prefix cut is the In1 segment from (42.000, 32.025) to
(40.950, 32.025) mm. In that input the R14 group has nine pads and
its witnessed In1 copper lies east of X74.85 mm. A short eastern
return joins one branch using one microvia and 0.167 mm of track.
The candidate still has 16 KiCad opens, 14 physical opens and orphan
copper. It is rejected. Compare a wider lower-edge In1 reservation
around both cuts, with up to 6 mm of consecutive inner-layer travel
and 16 outer microvias in the search. The existing selection criteria
still govern any result.

For GCLK, compare an additive COL_15_B alternate on In3/In4/B from
the retained joints at (83.10, 4.75) and (77.40, 8.75) mm. Reserve
the proposed GCLK capture at (82.775, 8.60) mm. Broader endpoints
can access a different route than the previously exhausted four-track
interval. Keep the existing column copper and require original groups
and no orphans after refill. This comparison authorizes no replacement.

The additive column comparisons from the In4 joint and the retained
rear-side via exhaust 12,062 and 80,573 states. Compare a local SCLK
exchange on the rejected VLED-window route by replacing only its
proposed In1 cut segment, between (42.000, 32.025) and (40.950, 32.025)
mm. Retain all other trial geometry and use adjacent F/In1 or In1/In2
access only. Require the VLED and all other original groups after
refill.

The local exchange finds a route in 1,189 states, but all three fills
retain the VLED split and 17 native opens. The wider guarded forward
search reaches 850,000 states. Compare a different routing constraint:
permit In1 as a via transition only, and route the horizontal path on
the other layers. Preserve the lower-edge supply windows and verify
all native groups before selection.

The wide reverse search reaches 600,000 states. With In1 lateral
travel disabled, the forward graph exhausts 111,812 states. Both roll
back to seven opens. The separate four-track local exchange finds a
3.036 mm detour with two vias but still leaves 17 KiCad and 15
physical opens. All remain unselected.

## Clock comparison from the five-open gauge trial

The verified SCLK capture and the separate latch endpoints replay on
the [five-open gauge trial](0452-switched-gauge-routing-from-seven.md).
The earlier complete SCLK path clears the new thermistor and gauge
copper but still divides VLED. Moving its proposed In1 run at the lower
edge outboard of the VLED fill reduces the result from 15 native and
13 pad-group opens to 12 native and 10 pad-group opens. It retains
both previously completed signals. Other In1 spans and via transitions
also divide the plane.

Compare additive VLED returns between actual separated pad groups and
filled-plane contacts on this ignored trial. Keep every original
conductor except the already scoped clock-access substitutions. Use
the ordinary spacing and established via rules. Keep the existing
power reservation, current limits, placements, and hardware enables.
This is a continuity comparison. Selection would still require the
electrical review for each changed supply path.

Six additive VLED returns reconnect all 42 pads. Two further
connections restore the two floating original copper branches.
Three refills confirm four matching opens and no orphan copper.
Native DRC adds five dangling-end findings. Compare local repairs
at the original VLED via, the COL_05_B stub and both ROW_SEL_00
contacts. Keep those original items. The unused newly proposed LAT
via may be omitted from this trial because it was added as an
endpoint comparison and does not complete LAT.

## Four-open SCLK replay

The row and column repairs reconnect the original stubs. A final
clock detour reserves the existing In1 VLED path to the via at
(78.800, 27.250) mm and restores its plane contact. The exact
[SCLK bridge study](../../mechanical/review/sclk-four-open-bridge-study.json)
adds 543 tracks, 52 adjacent microvias and six offset core vias over
the five-open trial. It includes 107.907 mm of SCLK track and
27.337 mm of VLED return copper. It replaces only the four additional
tracks scoped for the SCLK access. SCLK connects U1.28 to U3.20
and R3.1.

Run `tools/check-restored-column-routing.py --sclk-bridge-study`
with KiCad's Python interpreter. Three refills preserve all 195
original pad groups and 20,605 retained original conductors.
All 21,686 conductors attach to live pads. Native DRC retains
exactly the 104 inherited findings. The inverse restores the
original seven opens, copper declarations and filled polygons.

Use the four-open trial to compare the remaining latch, GCLK and
USB routes. The SCLK timing and added VLED and changed row current
paths still require electrical review before selection.
