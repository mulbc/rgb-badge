<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Coupon Rev A routing closure TODOs

Current selected board: [114 × 33 mm heartbeat checkpoint](../hardware/coupon/rev-a/staging/led-seen-routing-trial-114x33mm.kicad_pcb).
Baseline: seven KiCad and seven independently counted opens, 195 original
pad groups, 20,613 attached copper items, and 104 inherited design-rule
findings. Mark a connection complete only after a selected successor passes
the acceptance checks below. Record partial trials separately.

Best verified trial: [114 × 35 mm zero-open study](decisions/0448-shared-u1-clock-corridor-placement-comparison.md#zero-open-routing-study).
KiCad and the physical count agree on zero opens. All 195
selected pad groups survive, with exactly 104 inherited findings.
The selection and electrical review tasks below remain open.

## 1. Make room for the three U1 signals — in progress

- [x] Map the existing U1 contacts and compare small U1 moves. All 288
  sampled nonzero offsets collided with foreign copper.
- [ ] Find a shared escape corridor at the existing U1 position. Keep
  the USB pair corridor available.
- [ ] Close U1.27 `LED_LAT`. Reuse the verified latch endpoints as comparison
  evidence. Full bridge trials have cut supply groups or reached search bounds.
  - [x] Join both latch groups on the 114 × 35 mm trial while
    retaining the charger and row contacts, supply groups and
    the exact DRC ledger.
  - [x] Restore the three columns around the alternate U1 latch access
    on the separate two-open trial. The alternate access and the existing
    latch endpoints are temporary routing leads.
  - [x] Bring the R4.1 latch group to the F.Cu top margin at
    (32.700, 0.700) mm. Three refills preserve all original groups.
    The unfinished lead remains part of the two-open trial.
  - [ ] Find a continuous path out of the U1 pocket. A read-only exclusion
    of the adjacent charger-control trace enlarges the pocket but still
    exhausts the complete latch search before reaching the module.
- [ ] Close U1.28 `LED_SCLK`.
  - [x] Connect all three SCLK pads in the four-open trial and verify
    all 42 VLED pads, the original via faces and the exact DRC ledger.
  - [ ] Review the clock timing and altered VLED and row paths for
    selection.
- [ ] Close U1.29 `LED_GCLK`.
  - [x] Join U1.29 to TP6.1 in the zero-open trial and restore
    COL_08_B, the eastern ground group and the U38 reference return.
  - [ ] Review clock timing, the rerouted column and ground paths
    before selection.

Prior evidence: [clock pocket and placement tests](development/clock-seen-routing-continuation-2026-12-08.md)
and [latch endpoint and bridge tests](decisions/0447-front-latch-bridge-with-qualified-endpoints.md).

## 2. Close the two display-control links — complete

- [x] Verify that both endpoint recipes coexist with all original groups.

- [ ] Reserve a surface corridor for both links without cutting the
  measured USB supply and protected-battery connections.
- [x] Close `DISPLAY_CLEAR_OK` from U50.2 to the U49.2 group.
- [x] Close `HEARTBEAT_SEEN` from U50.6 to U49.3.
- [x] Refill and verify all original groups after each join.

The [clear endpoint plan](../mechanical/review/clear-front-access-plan.json)
and [seen endpoint plan](../mechanical/review/seen-front-access-plan.json)
provided the verified access inputs for the two links.

## 3. Close the USB data pair — corridor reservation starts in item 1

- [ ] Verify a continuous reference and the intended pair geometry against
  the controlled stack and connector fit requirements.
- [ ] Close `USB_D+` from R46.2 to U32.2 and `USB_D-` from R45.2 to U32.6
  in the same routing trial.
  - [x] Join both in the disposable 114 × 34 mm trial with a
    grounded In4 reference and the exact inherited DRC ledger.
  - [ ] Complete selection review for the outline and pair.
- [ ] Verify the pair, return path, skew, and impedance before selection.

## 4. Close the gauge supply and charger temperature input — reference checks pending

- [ ] Verify the exact MAX17048/MAX17049 and Murata NCU15XH103F60RC references
  against the existing pin and pad assignments.
- [ ] Close `+BAT_GAUGE_SW` while retaining the gauge switch topology.
  - [x] Connect all eight pads in the five-open trial and verify the
    gauge, USB supply and ground groups through three refills.
  - [ ] Review the gauge and restored logic supply paths for selection.
- [ ] Close `CHARGER_TS` from TH1.1 to the U41.1/TP34.1 group while
  preserving thermistor qualification and placement requirements.
  - [x] Replay both offset core contacts on the seven-open board.
  - [x] Trace the ground losses in the complete signal trial.
  - [x] Close the signal in the six-open trial while retaining TH1.2
    ground and both lower-edge stitch contacts. Replay passes three
    refills, exact inherited DRC and an inverse.
  - [ ] Complete electrical review and select the successor.

## Acceptance for each selected successor

- [ ] KiCad and the independent physical count agree on fewer opens.
- [ ] Every earlier pad group and all retained original conductors survive
  refill. Each proposed source exception is explicitly scoped and reversible.
- [ ] The design-rule comparison adds no findings. Replay, inverse, fault,
  and visual checks pass before selection.
- [ ] Commit and push the selected result and its validation evidence.
  Independent Gate A remains required before fabrication.

## Work log

- Baseline recorded from the selected nine-open board. The first new
  comparison is a wider read-only U1 placement and contact inventory.
- The restored column geometry gives U1.28 a pad-centered SCLK via that
  preserves all original groups. The proposed LAT lead blocks that via
  and every other sampled SCLK landing. The first two lead exchanges
  each exhausted 373 states. GCLK still has no usable capture.
  [Clock routing comparison](decisions/0448-shared-u1-clock-corridor-placement-comparison.md)
- A third LAT lead exchange also exhausted its search after 661 states.
  The two display-control endpoint recipes coexist across three fills
  with all original connections preserved and nine opens.
  [Display-control comparison](decisions/0449-shared-display-control-access.md)
- The 114 × 33 mm study closes DISPLAY_CLEAR_OK and restores the split
  ground branch. It reproduces eight opens, zero orphans and the exact
  104 inherited DRC findings. The owner confirmed the enclosure will be
  designed around the finished PCB. The wider outline is now the working
  routing source and enclosure fit remains open.
  [Outline comparison and validated replay](decisions/0449-shared-display-control-access.md)
- The controller-side HEARTBEAT_SEEN bridge reaches seven opens with
  no ground return changes. Three refills, the exact 104-finding DRC
  ledger and an exact inverse support selection.
  [Heartbeat checkpoint](decisions/0451-heartbeat-seen-on-33mm-outline.md)
- The SCLK pad capture works on the seven-open board. Neither direction
  of the fine bridge search reached a join.
  [Clock comparison](decisions/0451-heartbeat-seen-on-33mm-outline.md)
- The R45.2 USB escape is obstructed by an existing In4 trace. The
  tested local bypasses and small placement shifts did not resolve it.
  The fixed thermistor has no capture in the tested area, and both
  gauge searches reached their bounds.
  [Routing evidence](decisions/0452-switched-gauge-routing-from-seven.md)
- The via-to-via USB replacement clears both proposed resistor captures
  but severs the existing R80.1 supply branch. Guarded alternatives and
  additive supply returns did not recover it. The guarded SCLK bridge
  reaches the controller but splits VLED. Both studies remain unselected.
  [USB replacement evidence](decisions/0453-usb-coupled-escape-comparison.md)
  [Clock comparison](decisions/0451-heartbeat-seen-on-33mm-outline.md)
- A local COL_00_B detour gives TH1.1 a verified B/In4 capture while
  preserving every original group. The charger link remains open and
  the capture is an unselected study.
  [Thermistor access replay](../mechanical/review/th1-column-access-study.json)
- CHARGER_TS closes in the six-open trial. The original ground groups
  and stitch contacts survive, with zero orphans and the same 104 DRC
  findings. The seven-open board remains selected during electrical
  review.
  [Thermistor bridge evidence](decisions/0454-thermistor-upper-layer-access.md)
- The gauge trial closes `+BAT_GAUGE_SW` and retains `CHARGER_TS`.
  Native and pad-group counts both give five opens, with no orphan
  copper and the same 104 DRC findings.
  [Gauge bridge evidence](decisions/0452-switched-gauge-routing-from-seven.md)
- The SCLK trial retains both power-related joins and the original
  VLED copper. It leaves `LED_LAT`, `LED_GCLK`, `USB_D+` and
  `USB_D-` open. Continue the remaining comparisons on this trial.
  [Clock bridge evidence](decisions/0451-heartbeat-seen-on-33mm-outline.md)
- Moving R45 and R46 in a separate trial preserved both MCU-side
  links and the original R80 supply branch. Three refills still give
  four opens. The clean trial matches the inherited DRC ledger.
  Both resistor-side USB captures are now available for the joint
  route to U32.
  [Paired resistor access study](decisions/0453-usb-coupled-escape-comparison.md)
- Moving only the proposed SCLK via opened an offset LAT escape to In3.
  Three refills preserve SCLK and every earlier group. The LAT capture
  still needs a route to the module, and its forward search exhausts
  252 states.
  [Offset latch access](decisions/0447-front-latch-bridge-with-qualified-endpoints.md)
- The combined USB and LAT access replay leaves four opens, preserves
  the same original groups, and adds no findings with the temporary
  launch copper omitted. With all three launches populated, the only
  additional findings are the three dangling inner via faces.
  Replay with `tools/check-usb-paired-access-study.py --include-latch`.
- The alternate front-side R45 access reaches In2 while retaining
  the original MCU-side trace tip and all earlier groups. Both USB
  data nets remain open. Replay with
  `tools/check-usb-paired-access-study.py --front-r45 --include-latch`.
  [Front R45 comparison](decisions/0453-usb-coupled-escape-comparison.md)
- The corrected D− escape reaches B.Cu at (55.000, 18.500) mm
  on the front R45 trial. Three refills preserve the R95 ground
  branch and every earlier group. Continue the U32 connection from
  that actual track tip. Replay with
  `tools/check-usb-paired-access-study.py --dminus-midboard --include-latch`.
- D+ reaches In4 at (55.000, 8.900) mm on the same board as the
  verified D− escape. Continue both joins to U32. Replay both tips
  with `tools/check-usb-paired-access-study.py --usb-midboard --include-latch`.
- Both U32 approaches reach the existing lower edge through
  three refills with all earlier groups intact. Replay with
  `tools/check-usb-paired-access-study.py --connector-edge --include-latch`.
  Restore the measured ground interruption on both resistor approaches
  before combining the four lead ends.
- The R45 lead now reaches the lower edge with both original
  ground paths restored. Replay it alongside both U32 leads with
  `tools/check-usb-paired-access-study.py --r45-edge --include-latch`.
- All four USB leads reach the lower edge with the original APP
  supply restored. The combined replay preserves the original pad
  groups through three refills, with four opens and zero orphans.
  Replay with `tools/check-usb-paired-access-study.py --four-edge --include-latch`.
  Continue the clearance and paired electrical comparison from
  these actual endpoints. The straight spans need 0.70 mm more
  board depth, and their planar lengths differ by 15.80 mm.
- The fixed-outline D+ detours can connect the data pads, but
  refill interrupts the protected-battery branch. Several also
  interrupt the USB supply. Keep both supply paths in the
  clearance comparison and require the original groups to
  survive refill.
- A read-only 33.700 mm edge envelope balances the planar USB
  lengths at 124.805 mm per net with a single D− return. The
  replay checks the existing copper and four exact contacts.
  Plane coverage, electrical skew and refill verification remain
  open for an outline trial.
- The projected In4 reference can extend under all four USB
  tips. Six candidate ground bonds preserve the four-open
  baseline through three current-outline refills. Replay with
  `tools/check-usb-paired-access-study.py --four-edge --include-latch --reference-access`.
  The R46 reference patch is the first location to check for
  protected-battery continuity in the separate outline trial.
  The frozen-fill comparison preserves the branch at the recorded
  0.20 mm clearance. With the existing zone-width floor included
  in the geometry model, the cutoff falls between 0.210 and
  0.215 mm. Check the actual fill around R46 before any selection.
- KiCad's current-outline clipped refill confirms that the R46
  patch cuts the battery branch from 0.210 mm when its priority
  exceeds the original battery zone. Placing the reference at
  lower priority preserves that branch and the sampled
  centreline coverage at 0.225 mm. Full strip continuity,
  impedance and the final USB joins still need the enlarged
  outline.
- The two resistor-side midboard leads and both U32 edge leads
  coexist through three refills. Replay with
  `tools/check-usb-paired-access-study.py --midboard-connector --include-latch`.
  Use these verified endpoints to check routes that can leave
  the lower band before reaching the existing supply interruptions.
- Independent 0.00625 mm local scans isolate the two clock
  access pockets with the original fanout in place. LAT reaches
  its existing three copper layers and GCLK stays on B.Cu.
  Neither reaches a new signal transition with the existing
  via sizes and clearances.
- The geometry-only clock comparison identifies a shared
  west-side through-board opening with enough room for two
  vias if four more row and column tracks are moved. The
  individual controller approaches overlap, and the focused
  module-side searches produced no joins. No copper changed
  in the routing trial.
