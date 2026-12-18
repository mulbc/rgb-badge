<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Fixed-source routing continuation from eleven opens, 2026-12-07

The selected board remains at 11 matching native/physical opens, SHA
bcffb00931ea184d4c9c77291782ca59db1aad55e3cc97c931c650d61caeaa69.
All199 source groups,19845 attached conductors and483 exact parts remain
unchanged. These studies select no successor and produce no routed PCB.
The complete input-sense checkpoint passes hosted validation47835007721
at exact commit06fe18137bbdb198dbf6d3d7bf7f8fb1203c8606.

ADRs0396–0398 bound the following ignored RAM studies. The global0.050 mm
sampling uses ordinary0.20 mm width/clearance, supported full designed
captures, physical hole spans and weight24, with up to2000000 expanded states
per source. Its full-board extent includes the edge-mounted controls.

- CHARGER_TS exhausts3047 source-pocket states; the opposite source reaches
  2000001 states without a path. Its0.005 mm local access graph exhausts82637
  queued points with no supported B/In4 capture.
- ESP_EN's U51 source reaches2000001 states. The C5 direction finds193 proposed
  conductors at1792255 states,174 tracks/17 outer microvias/two offset cores,
  79.531666628952 mm. Refill splits ground and the APP supply, so the path is
  rolled back. The exact rejected recipe is frozen separately. Front- and
  In3-preferred comparisons each reach2000001 states without a route.
- DISPLAY_CLEAR_OK's U50 source finds163 proposed items at1311444 states but
  splits ground,USB,APP and battery groups; it is rejected. The opposite
  source reaches2000001 states without a path.

An independent reconstruction of the rejected ESP_EN path has17 native and15
pad-group opens, including33 orphan source conductors. Aggregate source split
reporting must not hide its multiple APP islands or padless copper. None of
these numbers is a reduction from the selected source.

The bounded ESP supply restoration remains incomplete. A direct2.563201123595
mm B-layer APP bridge joins the large APP groups but leaves16 native/14
pad-group opens and33 orphan source Cu. Five clear/hole-valid C70 capture
variants include samples restoring C70 to22 APP pads; their best count is
also16/14. Neither partial result is selected. Bottom-only, supported local
and wider actual-polygon ground searches exhaust8089,15735 and58261 states.
A front-preferred local replacement reaches500001 states. Fixed and offset
In3 captures for a proposed-only lift are blocked. No original Cu retirement
or footprint migration occurs.

A source control tests whether refill order accounts for the splits. Three
fresh refills in saved-file order and three in native producer order all
retain11 native/physical opens, every source group/conductor and zero orphans.
All54 individual exact integer zone XORs are empty. The selected source is
stable in both controls; the proposed route's splits are real failures.

The local TH1 screen keeps the battery-facing side and original10x8 mm sensor
reservation, every other part and every original conductor fixed. All1418
poses within1.5 mm are rejected:746 at pad copper,475 at courtyards and197 at
capture access. The comparison with ordinary TS leads up to0.60 mm also finds
zero clear samples. There is no pose migration, PCB or thermal claim.
The exact NCU15XH103F60RC manufacturer package/land recheck remains pending;
the official product page is inaccessible and an owner PDF has been requested.
The original sensor and hardware charge qualification remain unchanged.

Public evidence: mechanical/review/fixed-routing-discovery-11.json and
mechanical/review/esp-en-discovery-plan.json. Run
`python3 tools/check-fixed-routing-from-eleven.py` for the portable regression
guard. Native scripts/raw logs remain ignored under build/fixed-routing-11-discovery/.
Finite misses are not impossibility proofs. Continue complete routing; all
541 historical centre-via, electrical/thermal/stack/fit/process and independent
Gate A holds remain. Fabrication is prohibited.
