<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0334: Reject dangling selector remnants and freeze their private branch

Date: 2026-12-02
Status: Accepted for corrected RAM discovery only.

The frozen nine-retirement prototype has four stable fills and16 matching
opens/all205 groups, but native DRC has106 findings, adding track_dangling
on ee7edc8e-a24a-5fc0-a19f-1d0091a7cc0d and via_dangling on
e71cc515-fff4-5b4a-addc-ffd5f0258efb. Reject it; retain the original plan
2360fcfb83003894f623f99ac6591647f135bf4aaab69fe5c7967cc1873a9d8d
and raw evidence. No warning waiver or source selection is permitted.

A read-only original-source selector contact graph has144 objects. Preserve
U2.4 and original In1 Cu c020cb11-230a-5161-8ced-a46d3af59d84 as two
backbone anchors. Only articulation cuts leaving both anchors connected
may identify the moving PAIR08.2/R29.1 private branches. Their union has122
selector Cu. Its sole outside Cu junction is the retained In1 anchor; other
outside contacts are the moving pads. This includes the obsolete two
reported tips, and four old unsupported centre microvias. No GND or VLED
Cu is private or retired.

Freeze mechanical/review/pair08-front-pruned-discovery-plan.json SHA-256
`769dd1ff53b824fd1ee3d679e0d3bee195820763eeffe8b89baf65db291cdbb7`, including126 total typed
retirements, all original per-layer contacts and graph cuts/anchors. Recheck
these against the immutable original17-open source before RAM omission.
Keep all19104 other source Cu and the previous27 exact new Cu; restore both
actual outside Cu junctions and every original205 pad group. Require16
matching opens/GND197/VLED42/USB32/row18/selector3/gate4/no orphans and
all conductor/hole guards before a separate complete PCB plan.542 original
centre microvias remain held. All other ADR0333 qualification and release
holds remain; no corrected PCB may be written under this RAM-only scope.
