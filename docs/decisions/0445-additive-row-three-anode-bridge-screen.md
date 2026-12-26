<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0445: Screen a parallel row-3 anode path to open latch access

Date: 2026-12-14

Status: Accepted for RAM geometry comparison. The existing row trace remains in place.

The latch search from the frozen column restoration reaches In3. Its
439 tested core locations all have copper obstructions. At 55 locations
the only obstruction is ROW_03_A segment
afbfbc21-4e7f-5288-b524-9ced85e21f71, from (74.70, 8.45) to
(81.25, 10.15) mm. The 0.005 mm screen near those positions also finds
no copper-clear core location.

Compare an additive path between the existing F.Cu captures at those
endpoints using ordinary 0.20 mm F.Cu copper, unchanged 0.20 mm clearance,
and no new holes. Use the frozen 136-item restored-column input and a
0.025 mm grid over X73–83/Y5.5–13 mm, bounded to 150,000 states and
15 mm of added conductor. The original row conductor carries switched
LED current and stays intact throughout this comparison. Preserve the
current row circuit, all original pad groups, all retained original
conductors, and the existing limits and default-off behavior. The
previous three explicit signal replacements remain the only exceptions.

Check real endpoint contacts, full physical clearance, all source
groups, and three nine-open refills before retaining a parallel input.
This study does not authorize copying small-signal replacement policy
to a row power trace. A later row replacement would require a separate
review of current capacity, drop, return, thermal behavior, and the
complete original connectivity and manufacturing constraints.

The F-only graph exhausts 21,369 states. Compare F, In1, In2 and In3,
using only the existing supported contacts at (74.70, 8.45) and the
existing through via at (81.25, 10.15). Keep the same local window and
15 mm bound. Reserve the full 0.50 mm latch core capture at (79.60, 10.15)
on In2 and In3 with the original clearance. This reservation applies to
new copper and does not remove the original row trace.

The In3 route is independently continuous between the two retained vias.
Exact visibility simplification reduces it to two tracks meeting at
(80.45, 9.775) mm. It preserves all 197 original groups and 20,242 retained
conductors through three nine-open refills. The proposed path is 6.784218 mm
versus 6.767016 mm for the original trace, with equal width and layer and
no additional vias. Under equal copper thickness and temperature, the
trace-only DC resistance and loss at the same current scale by 1.002542.
This calculation excludes return paths, coupling, bends, via effects,
and manufacturing tolerances.
