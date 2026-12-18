<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0444: Trim unused proposed source access and continue the latch join

Date: 2026-12-09
Status: Accepted for ignored RAM continuation;no selected successor.

The supported-layer column search restores all197 original pad groups and
all20242 retained source Cu,with native/physical9,old APP/GND faces and zero
orphans. It has138 additions,16 outer/four core holes and20.887986 mm column
Cu. The latch remains open. This is a complete column restoration input,
not an open-count improvement or selected PCB.

The route attaches to the proposed source In2 diagonal at(84.77,7.26),before
its unused F-access tail. Remove only proposed F/In1 and In1/In2 accesses
at(84.98,7.05) and trim the proposed In2 diagonal's outer endpoint from
(84.98,7.05) to(84.77,7.26). Keep its actual core-side end(84.63,7.40).
Assign a fresh proposed ID to the trimmed track and preserve all original
source Cu/signatures/types. All three named original replacements and
qualified boot/row alternatives remain as scoped in0443. No fourth
original conductor,part,setting,profile or safety boundary changes.

Require full current/source-group preservation across three nine-open
refills and all full captures/holes/faces before using the trimmed136-item
input. Then route LED_LAT from actual U1.27 through its existing proposed
B/In4 capture to the real retained module-side LAT group. Use ordinary
0.20 Cu/clearance,full captures,actual0.25 hole floor,unchanged edge rule,
0.050/0.025 supported six-layer graph,weight24,max2000000 states/direction.
Keep column30 mm,LAT180 mm,total220 mm,eight offset cores and two column-only
full-span maxima. No new LAT through/centre hole.

Account explicitly for the two boot and one row-control supported accesses
introduced by the separately qualified bypasses:combined outer ceiling23
rather than the older two-net20. This extends only the routing-complexity
bound;it does not relax any physical copper/drill/edge/current rule or
qualify a fabricator stack. The trimmed column input uses14 outer/four core;
retain actual final counts and reject any source split. All197 original
groups/all20242 other source Cu,boot6/row3/column17/LAT3/full supplies and
zero orphans must survive together at eight matching opens before a PCB.
Exact104,replay/inverse restoring three originals,raw-net/drill/fault/source/
visual and separate selection remain mandatory. All electrical/timing/noise/
thermal/process/fit/stack/541 historical centre-via/manufacturer reference/
independent Gate A holds remain;fabrication is prohibited.

The public restored-column plan records 136 additions, including 14 outer
microvias and four core vias, with 20.591001 mm of new column conductor.
The independent native reconstruction confirms three nine-open refills,
all 197 original pad groups, all 20,242 retained conductors, and the complete
17-pad column. The 0.050 mm and 0.025 mm forward latch searches exhaust
8,418 and 32,883 states respectively. The bottom/inner pair at 0.025 mm
exhausts 28,551 states. A current-source check of the older latch proposal
finds 80 copper conflicts. These searches leave the latch open.
