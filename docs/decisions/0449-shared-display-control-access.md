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
