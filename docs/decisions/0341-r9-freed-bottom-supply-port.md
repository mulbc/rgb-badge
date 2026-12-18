<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0341: Screen R9 at the retained supply port in the freed PAIR08 space

Date: 2026-12-02
Status: Accepted for read-only RAM placement and surface-lead screening.

ADR0340's additional338 poses fail (48 courtyard/290 pad-Cu); no route or
source change follows. The selected front PAIR08 move frees a distinct B
space while retaining all original GND/VLED Cu. Screen exact1k ERJ2RKF1001X
R9 alone at B79.325,17.15/0, using the actual original PAIR08 supply pad
location78.825,17.15 as a prospective retained source port. Require actual
source Cu contact rather than an assumed continuation. If needed screen
centres within0.30 mm at0.025 steps and cardinal angles.

Keep all19155 source Cu and482 other poses fixed, verifying every actual B
courtyard and moved pad against foreign source Cu. Probe ordinary0.20 mm
B direct/one-bend leads to actual PAIR04 gate pads/straps, then a bounded
B-only0.05/0.025 graph, x76–82/y7.5–19, maximum15 mm/100000 states.
No conductor is added/omitted, no PCB is written and no hole/profile/current/
package/pin/default-off change occurs. Any later R9 capture retirement and
complete15-open restoration require separate exact original-contact freezing
and all204-group/source-Cu/exact104/replay/inverse/fault/source/visual gates.
542 historical centres and every fabrication hold remain unchanged.
