<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0411: Select the complete source-preserving reset join

Date: 2026-12-07
Status: Accepted for CAD continuity only; fabrication prohibited.

Select `led-esp-reset-routing-trial-114mm`, SHA
12ceb0352bea707b471ec2ba0da8de776be12bf270fb7ecb3001bfce3330859c,
after all ADR0410 prototype gates pass. Native and independent physical opens
fall from11 to10. All199 original groups and19845 attached source Cu survive;
483 exact parts, poses, pins, fields, profiles and nonconductor declarations
remain fixed. The five-pad ESP_EN group is C5.1/R43.2/TP2.1/U3.3/U51.3.

The frozen227 additions contain208 ordinary0.20 tracks,16 supported0.30/0.10
outer microvias and three offset0.50/0.30 In2/In3 cores. No source conductor
retires. Reject the244-item proposal that retains pad groups but loses27
original ground conductors and the original ground via's In2 face. Preserve
that negative plan and the healthy186-item partial input as fault fixtures.

Exact inherited104, full designed annuli, actual hole spans/contacts/plane
witnesses, original via faces, two independent three-fill byte-identical
replays, three byte-exact parent inverse refills with nine empty zone XORs,
53 fault/drill controls,61 source commands, canonical pin map and24 native
before/after visual panels pass. Checkpoint: mechanical/review/
esp-reset-routing-checkpoint.json. Public gate: tools/check-esp-reset-routing.sh.
No rule relaxation, dummy overlap, filled-cache replacement or source retirement.

Ten opens remain. All541 historical unsupported centre microvias, controlled
stack/process/connector fit, electrical/thermal qualification and independent
Gate A holds remain. No current/protection/default-off change, hardware
operation claim or fabrication release follows from this source selection.
