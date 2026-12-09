<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0368: Select the complete charger-reference source

Date: 2026-12-03
Status: Accepted for continued CAD routing; fabrication prohibited.

Select led-charger-reference-routing-trial-114mm, SHA
88baa513344070a03a8d993b23ac318a14b6916b3f5b3f6002bf82be1e5788a7.
All202 source groups/all19161 original attached Cu,483 fixed parts,
APP47/GND197/VLED42/USB33/gauge2 and complete reference3 survive with
13 matching native/physical opens and zero orphans. Add only103 ordinary
tracks/four outer microvias; no original retirement or rule change.

Exact inherited104 native findings,three prototype fills,two independent
three-fill replays,three byte-identical inverse14-open parent fills,all202
inverse groups and nine empty integer filled-zone XORs pass. All48 controls
pass, including seven actual native pad/lead/via disconnections and an actual
same-span new-drill fault. All56 portable source commands,canonical circuit/
pin checks and12 native layer review panels pass. Direct canonical checks
precede commit. The rejected APP-splitting112-item plan remains unselected.

Zero opens remain unfinished. Keep the14-open parent immutable and all541
historical centre microvias and analog-noise/shunt-load/transient,electrical,
default-off,current-sharing,timing,thermal,part,controlled-stack,via-in-pad,
process,fit and independent Gate A holds unresolved. This is CAD continuity
evidence,not hardware performance or a fabrication release.
