<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0374: Reject the dangling CC1 lead and use the real retained endpoint

Date: 2026-12-04
Status: Accepted for bounded RAM correction and subsequent ignored qualification.

The first0373 prototype has12 matching opens/all201 groups/all19268 source
Cu but105 native findings. Reject its new track_dangling warning on proposed
0919213e-b340-45f5-bcb9-d17619b46a7f, a short In1 lead from106.600,15.550
to an interior projection on the retained vertical CC1 track. Continuity
alone is insufficient. Preserve the first full plan/PCB/DRC evidence unchanged.

Replace only two unselected proposed In1 tracks: that short lead and
cd8f11c6-3f0c-4256-a3fd-7c90cc819c75,106.075,15.550→106.600,15.550.
Use one ordinary0.20 mm lead from106.075,15.550 to the actual original
CC1 F/In1 capture106.700,17.500. Retain the original capture,vertical track
and every19268 original item unchanged. No original Cu retires or is split.
This explicitly supersedes0372's proposed310-item retention only for these
two failed items; all56 supply-restoration items stay unchanged.

Recheck full native source/new Cu,holes and all201 source groups/attached Cu,
VLED42/USB33/APP47/GND197,separate complete CC1/CC2,12 matching opens and
zero orphans in RAM. Freeze the corrected full plan/contact ledger before
writing its ignored prototype. Require exact104,replays,inverse,fault/source/
visual gates before separate selection. No dangling warning may be waived.
All existing current/protection/Type-C/electrical/process/fit/Gate A holds
remain; no source or fabrication release is authorized by this correction.

The straight17.500 mm endpoint lead conflicts with retained USB_CONN_DM
In1 track a5eedbea-3209-57a4-a4b3-0efb05731bbe and is rejected in RAM.
Permit an ordinary In1 tail search from106.075,15.550 to either actual
retained CC1 capture106.700,17.500 or106.300,11.550, x105–107.25/y10.75–18.25,
0.025 mm eight-neighbour steps,100000 states/15 mm per endpoint. Screen
every foreign source/new Cu. Prevent overlap with retained CC1 Cu outside
the chosen endpoint's0.275 mm joining neighbourhood; do not add a long
overlapping dummy lead to suppress the dangling warning. All original Cu
and all other proposed Cu stay fixed; every complete-source/qualification
gate above remains mandatory.
