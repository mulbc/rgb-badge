<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0386: Independently search the existing VBUS sense connection

Date: 2026-12-04
Status: Accepted for bounded ignored RAM-only discovery.

The selected source remains the qualified12-open CC1 board,
6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.
R71.1 on VBUS_CONNECTOR is isolated at32.750,10.250 mm; its intended
existing main group has seven pads,including J1's combined VBUS lands,
C60.1,R97.1,R99.1,TP32.1 and U45.5. Route this resistor's sense branch
without changing the VBUS power trunk,divider values,USB qualification,
current/charge limits,protection or fail-safe enable behavior.

Exact R71 remains Panasonic ERJ2RKF8873X. Manufacturer29-May-2025 ERJ
catalogue page4 body/terminal drawing was rendered and checked from
ignored SHA78825b819853a63f57cc18214f321d2f1da9dc205a7e58af7db18ae73563e378;
the existing local1.0 mm terminal pitch/0.50×0.50 mm lands stay unchanged.
Exact GCT USB4505-03-0-A A2 VBUS numbering/combined lands were rechecked
in0373's source review; no connector,TVS,capacitor or IC footprint changes.
All other cited source component references and library audits remain.

Permit fixed ordinary0.20 mm Cu/0.20 mm spacing,0.025 mm eight-neighbour
graph,x25–109/y0.7–31.8 mm,2000000 states per direction and180 mm signal.
Use at most16 supported outer0.30/0.10 mm microvias/eight offset0.50/0.30
mm In2/In3 mechanical cores and two0.50/0.30 mm full-span through vias.
Screen every actual foreign source/new Cu and physical hole,unchanged
0.25 mm hole-edge spacing and actual0.50 mm copper-edge clearance.
Through holes require the conservative0.751 mm board-centre inset and
have no projected/aligned close-hole exception. No new centre microvia,
narrow track,rule relaxation or original Cu retirement/move is permitted.

Require every200 original pad group/all19653 original attached Cu,all483
exact parts/profiles,GND197/VLED42/USB33/APP47,complete separate CC1/CC2,
VBUS_CONNECTOR8,11 matching native/physical opens and zero orphans.
This study is independent of the unselected coupled column/LAT proposals;
never combine their recipes without full source/new interaction proof.
Freeze the complete plan before PCB; exact104,replay/inverse/fault/source/
visual and separate selection gates remain. Sense-noise/timing/partial-power,
current/return,thermal/process/fit/controlled-stack,541 historical centre-via
and Gate A holds remain. No current limit or fabrication permission changes.
