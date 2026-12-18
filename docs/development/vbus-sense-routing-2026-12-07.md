<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete input-sense routing, 2026-12-07

The selected CAD study has 11 matching native and independent physical open
connections, down from 12. R71.1 joins the existing VBUS_CONNECTOR group,
including TP32 and the connector, for eight pads. Every 200 preceding pad
group and all 19,653 original attached copper items survive. All 483 exact
parts, pin assignments, poses, fields, profiles and nonconductor declarations
remain unchanged. GND197, VLED42, USB33, APP47, reference3, gauge2 and separate
CC1/CC2 three-pad groups remain connected, with zero orphan copper.

The final plan adds 192 conductors: 162 ordinary 0.20 mm tracks, twenty
supported 0.30/0.10 mm outer microvias and ten offset 0.50/0.30 mm In2/In3
mechanical buried vias. Total new track length is 88.224691244931 mm,
including 86.871137854338 mm of input-sense signal and 1.353553390593 mm of
VLED restoration. There are no new through or centre microvias. Full designed
capture annuli are checked independently of unused-pad flashing. Physical
hole spans and clearance floors remain unchanged.

The first complete 193-item prototype restored the aggregate pad groups but
created a dangling original APP via face. It is rejected at 105 findings.
The direct In4 tie also fails foreign-copper clearance. Automatic approval
review rejected retiring four original APP conductors because it conflicts
with source preservation; that proposal was abandoned without execution.
Instead, a local B-layer lift replaces only three proposed signal tracks.
The original APP strap and both original In4 via contacts remain intact,
allowing the three proposed APP repair items to be omitted. The complete
192-item correction preserves every original conductor and exact inherited
104 DRC findings. ADRs 0386–0393 and the frozen first/rejected plans retain
the failed studies and the accepted correction.

Manufacturer drawing review used the ignored Panasonic ERJ datasheet,
29 May 2025, page 4, SHA
78825b819853a63f57cc18214f321d2f1da9dc205a7e58af7db18ae73563e378.
Exact R71 ERJ2RKF8873X remains 887 kohm, 1%, with unchanged package/lands.
The owner-supplied GCT USB4505-03-0-A A2 drawing, both sheets, SHA
b1ea604d8e579ee60bf3db78fc55a300bc107cb3bdb3ac3e6c881955898b52ad,
confirms the unchanged combined VBUS terminal numbering. No current-setting,
part substitution or connector thickness change is made. Vendor material
remains ignored and uncommitted.

The prototype and two independent three-fill replays reproduce SHA
bcffb00931ea184d4c9c77291782ca59db1aad55e3cc97c931c650d61caeaa69.
The inverse removes only the additions and first proves exact original raw
Cu and nonconductor declarations. Restoring the original producer's native
Cu declaration order then gives three fresh refills, each exactly equal to
parent SHA 6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77,
with all 200 original groups, 12 opens and nine empty exact integer zone
XORs. No filled-cache copying or nonzero XOR tolerance is used. ADR 0394
records the order sensitivity and the complete byte-preserving permutation.

All 52 fault/drill controls, 59 portable source commands, canonical pin-map
check and 24 native before/after visual panels pass. The controls include
actual signal and supply disconnections, loss of an original via face,
full designed capture collisions and actual same-span hole proximity.
Evidence remains ignored under build/vbus-sense-routing/. Public validation:
`./tools/check-vbus-sense-routing.sh`. The machine-readable checkpoint is
mechanical/review/vbus-sense-routing-checkpoint.json.

Selected commit06fe18137bbdb198dbf6d3d7bf7f8fb1203c8606 passes
[hosted validation47835007721](https://github.com/mulbc/rgb-badge/actions/runs/47835007721),
verified against the exact selected head.

Continue the eleven remaining connections. This is CAD continuity evidence.
All 541 historical unsupported centre microvias, controlled stack/process,
connector fit, USB electrical/ESD/partial-power, analog/signal/current/thermal
qualification and independent Gate A holds remain. Hardware operation and
fabrication release are not established.
