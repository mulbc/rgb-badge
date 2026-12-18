<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0446: Compare the row-3 bypass and latch core together

Date: 2026-12-14

Status: RAM feasibility comparison. Independent electrical review remains required before any selection involving the row current path.

ADR0445's two-track alternative joins the original In3 captures at
(74.70, 8.45) and (81.25, 10.15) through (80.45, 9.775) mm independently.
It retains the same layer, 0.20 mm width, and original vias. Its calculated
trace-only resistance increase is 0.2542% at equal thickness and temperature.
The existing row current limit and protection settings remain fixed.

Compare the exact substitution of the single original ROW_03_A segment
afbfbc21-4e7f-5288-b524-9ced85e21f71 in ignored RAM. Freeze its signature
and retain every other row conductor and original row connection. The
three earlier named signal replacements remain as recorded in ADR0444.
Check full native geometry, every original pad group and all 20,241 other
original conductors across three nine-open refills before searching for
the latch join. Any additional original disconnect rejects the trial.

Screen the supported latch core at (79.60, 10.15) on In2/In3 against the
actual row alternate and every retained conductor and drill. Use the
existing 0.20 mm conductor and clearance rules and the unchanged 0.25 mm
physical drill spacing. Preserve all boot, row and power circuitry.
This isolated comparison leaves current capacity, return continuity at
switching frequencies, thermal behavior, independent Gate A, and all
prior routing and manufacturing acceptance checks open.

The 138-addition in-memory input preserves all 197 original groups and
20,241 retained original conductors across three nine-open refills.
Input SHA-256 is
f93c57d3d1c522bb160e440c99a70750278805e246a93f47941071787ff07a6e.
The exact latch core at (79.60, 10.15) passes full copper capture and
physical hole clearance in this input. The core probe alone establishes
geometry; the complete latch route and source checks determine whether
the open count can fall.

The In2-preferred full latch search reaches the other group after 230,535
states but cuts eight VLED pads, two GND pads and seven USB supply pads
from their source groups. The proposal also exceeds the via budgets.
The In4-preferred search exhausts 8,320 states. Retain only the local
proposed access from the existing U1.27 capture to the front stack at
(79.40, 9.70) for a separate continuity comparison. Recheck all captures,
drills, original pad groups, retained conductors, and plane faces across
three refills. The full rejected path conveys no acceptance to this subset.

The isolated 25-item front access passes three nine-open refills with all
197 original groups and all 20,241 retained original conductors. Its
real U1.27 group includes the new front capture. Full capture and drill
checks pass, with 26 total new vias in the combined input. Compare a route
from this physical front capture toward the actual retained module-side
LAT group, still requiring ADR0444's combined via limits and all original
group preservation. Prefer front travel to limit new inner-plane cuts.

The 0.025 mm reverse search from the earlier column-only input reaches its
2,000,000-state bound. The new row-substitution F-preferred full-board
comparison finds a route after 616,048 states, but splits seven original
USB supply pads and three protected-battery pads. It is rejected.
The independent local subset is preserved in
[the latch front access study](../../mechanical/review/latch-front-access-study.json).
Its verified front capture is (79.40, 9.70) and the module-side join is
open. The normalized search input SHA-256 is
e085a9f0be0c1c7d5df4d822eb097e068cc7b621a86c9ec2a53585bcc0932093.

On the module side, compare only the five proposed items from the
retained B.Cu contact at (32.75, 8.50) to the offset core at (33.25, 8.00)
and sample an In2-to-front exit in X32.5–35/Y6.5–9.5. These are endpoint
comparisons. The separate complete-route via and source acceptance limits
still apply.

For the six-layer follow-up, exclude new In3/In4 lateral copper and drill
captures in X70–80/Y28–32.5 around the lower-edge supply neck. The prior
proposed bridges through this strip cut original supplies. This search
restriction protects that known area while preserving the original full
native continuity and geometry acceptance criteria.

The broad X70–80/Y28–32.5 reservation exhausts 1,556,029 front-preferred
states and 1,559,187 bottom-preferred states. The separate fine unrestricted
comparison after the row substitution joins LAT geometrically but cuts
VLED, ground, USB supply and protected-battery groups. It is rejected.

Refine the search reservation to X71.5–76.8/Y29.5–32.5, the lower-edge
area containing the earlier USB and battery repair contacts. Keep the
same full source preservation after refill. The smaller reservation is
a search hypothesis; it does not waive any actual plane split.

Native refill comparisons on the rejected bridge isolate two adjacent
prefix changes. With the first 144 additions the USB group survives.
Adding In3 element fff664d9-08d7-42ce-a79a-69f4785d4e8f from
(72.05, 30.15) to (72.10, 30.20) mm disconnects seven USB-supply pads.
The battery group survives the first 148 additions. Adding In4 element
26f11e59-5baf-4bdc-8b35-b595e213c9bf from (72.40, 30.35) to
(72.70, 30.65) disconnects three protected-battery pads. These are
interactions with the preceding route geometry.
Compare a focused X71.8–73.0/Y29.8–32.5 exclusion for new In3/In4 copper
and captures, retaining the complete physical and source acceptance checks.

The narrowed supply reservation exhausts 1,559,284 states in the
full-layer front-preferred comparison. Its via-bounded counterpart
exhausts 1,213,740 states, and the focused cut-location comparison
exhausts 1,214,097. Every trial returns to the verified nine-open input.
No complete latch bridge passed. The selected source keeps nine opens,
and the published two-endpoint reconstruction remains reproducible.
