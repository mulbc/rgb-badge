<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0452 Switched gauge routing comparison from seven opens

Date: 2026-12-14

Compare an additive route from the U35.2/U35.3 group to the existing
six-pad `+BAT_GAUGE_SW` group on the selected 33 mm board. The
[MAX17048 TDFN pin diagram](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17048-MAX17049.pdf#page=6)
and the existing gauge capture contract identify CELL and VDD on pins
2 and 3. The exact previously recorded PDF remains unavailable locally.
This comparison keeps the captured switch topology, pad assignment, I²C
isolation and all device settings.

Use the surface backbone with the known supply window reserved, ordinary
0.20 mm track and only the established via spans. Require no original
copper retirement, all prior groups and copper after refill, six matching
opens, no orphans and no new DRC findings before selection.

Compare the charger-temperature route separately using the same geometry
rules, from TH1.1 to the existing U41.1/TP34.1 group. Keep TH1's location,
the charger thresholds and all qualifications fixed. Murata's
[part-number list](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/static-model/component-list-ntc-2508.ashx?cvid=20250930011345000000&la=en#page=2)
identifies the specified part. The exact delivery drawing remains needed
for selection. The route comparison only builds on the existing captured
contacts.

The first charger-temperature route exhausts 3,035 states. Compare bent
rear leads from the existing TH1.1 pad within 2 mm, using 0.025 mm samples
and full B/In4 capture and hole checks. Keep the placement fixed.

The 2 mm screen reaches 4,432 rear lead samples with zero geometrically
clear captures. The densest foreign copper includes In4 COL_02_R,
COL_00_B, COL_02_B and ROW_SEL_05. Expand the fixed-pad lead search to
3.5 mm to check whether an exterior capture is accessible before
considering any change to those conductors.

The 3.5 mm screen reaches 8,295 rear lead samples and still finds zero
positions with full copper clearance. No footprint move or charger
configuration change is selected.

The follow-up 5 mm rear lead screen reaches 11,901 samples. It still
finds no clear capture from the unchanged TH1.1 placement.

The 8 mm screen reaches the same 11,901 samples, with centers confined
to X53.75–55.825 and Y11.25–16.30 mm. The 5 mm result already covers
the reachable rear pocket.

A minimum-conflict inventory of that pocket finds individual In4
column tracks that block otherwise clear candidates. The shortest
nearby option is TH1.1 at (54.250, 15.425) mm, where only the long
COL_00_B track b4783df0-cb0d-57af-8feb-258a3a9f8615 conflicts.
Reserve the capture and check an additive alternate between two real
points on that track, (53.30, 15.25) and (55.30, 15.25) mm. Require
all original groups and no orphans after refill. Keep the original
track, thermistor placement and charger settings during this test.

The alternate reaches both points after 1,534 states with 2.228 mm
of track and two outer microvias. Three refills preserve seven opens,
all original groups and zero orphans. In memory, replace only the
2 mm interval under the proposed capture. Recreate the two unchanged
outer lengths from the same source track, then add the TH1 access.
Check the original column group and every other source group before
searching the charger bridge. Physical thermal qualification remains
pending.

The local replacement and TH1 microvia preserve all 195 groups across
three refills. The forward charger search exhausts 400 states.
Compare other capture points inside the same restored interval for
clearance to both B/In4 and In3/In4. A second supported microvia
could open a different escape layer without another column change.

The verified COL_00_B detour leaves one B/In4 landing and no clear
In3 face. Conditional screens on the original board identify two other
stack-capable positions, (55.375, 16.200) and (55.125, 12.300) mm.
They are blocked respectively by single In4 tracks on COL_01_R and
COL_04_R. Compare short additive alternates on the seven-open board
using those two reservations separately. Keep the existing conductors
until each alternate passes native continuity.

Neither stacked option yields an additive bypass at either endpoint
span. A separate local screen on the verified COL_00_B input reaches
211 In4 centers with zero clear In3 transitions. From the existing
TH1 via, the 0.025 mm bridge search exhausts 1,540 states. The reverse
comparison reaches 750,000 states. The
[thermistor access replay](../../mechanical/review/th1-column-access-study.json)
remains available with seven opens, 20612 retained original
conductors and every original pad group intact. Run
`tools/check-restored-column-routing.py --th1-access-study` with
KiCad's Python to verify it across three refills.

For USB corridor planning, inventory the four existing rear-side data
pads separately for finite rear leads and supported B/In4 access within
1.0 mm. This read-only screen does not choose a differential spacing or
impedance. Those depend on the controlled stack and reference geometry.

The first screen finds zero access alternatives at R45.2, six at R46.2,
and 61 and 693 at U32.2 and U32.6, respectively. Expand the resistor-side
screen to 2 mm and compare whether any two alternatives can coexist
without crossing lead copper or violating hole-to-hole clearance.

The larger resistor-side screen still finds zero at R45.2 and six at
R46.2. The existing USB_DN_MCU In4 segment from (43.2, 8.95) to
(47.3, 8.95) mm overlaps all 238 reachable R45.2 capture positions.
For planning only, compute the possible capture positions conditional
on moving that exact track. Keep it on the board and in the connectivity
model. Use the result to decide whether a coupled pair layout is
worth testing.

The conditional screen identifies 100 geometrically available R45.2
captures. Both the pad-centered R45.2 candidate at (46.75, 8.75) mm
and the offset R46.2 candidate at (49.55, 8.75) mm contact their own
pads directly. Their centers are 2.80 mm apart. Reserve both capture
envelopes and compare an additive In3/In4 alternate between the two
ends of the USB_DN_MCU obstruction, leaving the original conductor
in place. Allow up to two supported adjacent microvias and at most
10 mm of added copper. Any subsequent replacement requires a paired
electrical and controlled-stack review.

The local In3/In4 alternate exhausts 10,105 states. The existing
USB_DN_MCU trace stays in place and no differential join is selected.
Compare the same contacts with a rear-side B/In4 alternate and both
capture envelopes still reserved.

The rear comparison exhausts 9,845 states. As a geometry inventory,
compare R45 offsets of up to 0.50 mm at fixed orientation. Require both
lands to clear foreign copper, the original connected pad to retain
direct contact with existing copper, and the moved resistor to clear
nearby courtyards before considering the access geometry.

All 81 placements clear the neighboring courtyards. Forty-one retain
R45.1's direct contact with the existing trace. Only the original
placement clears the foreign copper and retains that contact. A new
USB escape therefore needs a coupled local copper and placement study.

The forward gauge route reaches the one-million-state bound and returns
to the seven-open board. Compare the reverse direction from the existing
switched group toward U35 without changing those constraints.

The reverse search also reaches one million states without joining the
groups. The selected checkpoint still has seven opens.

A forward comparison permitting 5 mm local inner-layer legs, while
reserving the measured lower-edge supply window, reaches the
900,000-state bound and also returns to seven opens.

The finer 0.025 mm gauge comparison with an In2 preference and a
restricted X43–111 mm window also reaches 900,000 states. It leaves
the original two gauge-supply groups intact and seven opens.

## Comparison on the six-open thermistor trial

Continue on the verified [thermistor trial](0454-thermistor-upper-layer-access.md).
The source group is U35.2/U35.3 with three rear tracks; its nearest
target pads are C64.1, R101.1 and R102.1. The original target group
also includes U46.1, SW2.7 and C39.1. The initial fine forward
search reaches its 900,000-state bound. The fine reverse search
exhausts 337,390 states.

The longer-leg reverse comparison reaches U35 after 68,785 states.
Three replayed fills count ten native opens and nine pad-group opens.
The route splits two ground branches, the USB logic supply and the
protected battery supply. It leaves three original conductors
unattached. Keep the six-open input for further comparisons.

The first ground cut in the route prefix is an In2 track between
(63.650, 9.000) and (64.100, 9.450) mm. The first USB supply cut is
an In3 track at Y30.200 mm between X71.850 and X72.700 mm. The
first battery-supply cut is an In3/In4 capture at (75.650, 31.050) mm.
Physical reserve checks on every segment avoid those three locations
in a second reverse comparison. That route still splits VLED and
ground elsewhere. Restrict the next comparisons to the northern
and southern corridors or disable lateral routing on In1 to protect
the VLED fill. Preserve the thermistor join and all original
connections in every accepted result.

The northern corridor exhausts 201,408 states. The southern route
reaches U35 after 443,142 states and splits VLED, ground and the
connector's VBUS group. With lateral In1 routing disabled, the
reverse route reaches U35 after 276,071 states and preserves VLED.
Its refill isolates five ground pads including TH1.2 and seven USB
supply pads. The comparison that also reserves all original In2
ground fill exhausts 56,204 states.

## Five-open gauge replay

A short ground return restores the R24/R89/R90/U39 branch. A
1.107 mm USB logic supply return restores all seven separated
USB logic pads. Both additions coexist through refill. The only
new open at this point is TH1.2. Its ground first breaks when the
gauge route adds the In2 track between (54.100, 30.550) and
(54.850, 31.300) mm.

Two comparisons restore TH1.2. The lower-edge gauge reroute is
0.398 mm shorter and uses three fewer vias than adding a separate
ground return. It retains both of the earlier return additions.
Use the lower-edge trial for subsequent routing comparisons.

The [gauge bridge study](../../mechanical/review/gauge-five-open-bridge-study.json)
adds 207 tracks, 12 adjacent microvias and seven offset core vias
on top of the six-open trial. It adds no further source retirements.
The switched gauge supply has 98.489 mm of new track and connects
all eight pads. The three CHARGER_TS pads, the complete original
ground and USB supply groups, and both original lower-edge stitch
faces remain connected. All 21,089 conductors attach to live pads.

Run `tools/check-restored-column-routing.py --gauge-bridge-study`
with KiCad's Python interpreter. Three fills and native DRC agree
on five opens and the exact 104 inherited findings. The inverse
restores the original seven opens, copper declarations and filled
polygons. The selected checkpoint remains at seven opens while
electrical review covers the new gauge supply and logic supply
paths and the thermistor trial's existing review items.
