<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0301: Off-pad front-cell plane captures

Date: 2026-11-24
Status: Accepted for bounded RAM-only prerequisite discovery.

The original125244-pose screen has148 native pad/strap/courtyard-clear
poses;116 were rejected only at direct plane captures. Test exact PAIR05
F83.5,11.0/270, a previously pad-clear pose, with R10 F83.1,14.1/0.
Reuse real supported power capture F/In1 at82.75,14.025 mm and GND
F/In1/In2 stack at84.05,12.175 mm from the original qualified cell.
Route short ordinary0.20 mm power/gate resistor leads. Ground may use a
real F dogleg from84.15,10.075 through84.9,10.075 and84.9,12.175 to
84.05,12.175. Keep the same exact111 prospective source omissions.

Screen actual R26 within3 mm of selector/ground on the original0.10 mm
cardinal grid with ordinary short leads and actual source/mutual Cu and
courtyards. No part/value/field/numbered-net substitution, source geometry,
rule/current/profile or additional retirement change. All captures and new
mutual holes must pass the unchanged original native policy. No new
centre/through hole. Reusing a coordinate alone is not source-plane proof.

A clear template must later pass independent exact pad transforms, every
original identity/field/local pad and all480 fixed poses, native GND197/
VLED40/gate4, all19256 retained attached source Cu/no orphans, with row
and selector explicitly pending. Only subsequent complete20-open/all210-
old-group native continuity may precede separate exact PCB qualification.
No template selection or PCB write. Original DRC/replay/inverse/fault/
source/visual/part/timing/electrical/stack/Gate A holds remain; fabrication
is prohibited.
