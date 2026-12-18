<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0391: Freeze the fully restored 11-open input-sense plan before PCB

Date: 2026-12-04
Status: Accepted for ignored PCB qualification only; unselected.

The0390 combined RAM plan joins all eight VBUS_CONNECTOR pads and restores
all42 VLED/all47 APP pads. It preserves all200 source pad groups/all19653
original attached Cu and483 exact parts/profiles,with GND197/USB33 and
separate complete CC1/CC2. Both native and physical counts are11,no source
group or retained Cu is lost and no orphan Cu remains. No original item
retires,moves,changes net or is substituted.

Freeze mechanical/review/vbus-sense-routing-plan.json before any PCB write.
Source is exact12-open6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.
Add193 Cu:163 ordinary0.20 mm tracks,twenty supported0.30/0.10 mm outer
microvias and ten offset0.50/0.30 mm In2/In3 mechanical cores. No new
through or centre microvia. Signal keeps the rejected forward177-item
geometry; VLED adds eleven F tracks/two F/In1 captures,1.3535533905932735 mm;
APP adds two B/In4 captures and one2.8 mm B bridge at x91.100 between
y26.300 and23.500. Signal85.3342846039141 mm,total89.48783799450737 mm.
All original/new Cu and physical hole checks pass under unchanged rules.

Freeze exact finite original contacts and original/current individual
filled-polygon contacts carrying retained original connected-Cu witnesses.
No arbitrary plane/net label is sufficient. Both rejected forward/reverse
ledgers remain unselected,as do failed signal-lift and column/LAT studies.
Equal-count partials are not accepted progress.

Require exact104 native payloads,stable independent three-fill replays,
inverse original-source declarations/Cu/all200 groups/nine empty integer
zone XORs and lossless raw-vs-parent representation reporting,physical
fault/drill/source/canonical pin and native visual gates before separate
selection. Zero opens and all sense/partial-power/return/thermal/current,
process/fit/controlled-stack/541 historical centre-via/Gate A holds remain;
no hardware-operation or fabrication release is authorized.
