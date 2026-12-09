<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0309: Frozen complete R12 gate prototype

Date: 2026-12-01
Status: Accepted for ignored PCB qualification only.

The exact ADR0307 RAM template passes18 native/physical opens, all207
original groups and19477 retained source Cu, GND197/VLED41/USB32/gate4,
zero orphans. Freeze `mechanical/review/r12-gate-routing-plan.json` SHA-256
`febb1157e6cd0cf557c5df591369fc8e382a13fb7d62e6639f31063280b46eea` before any PCB write. Source19 SHA is
`c6cc1c5b589d6abbaa90c0ce6b805ec58e2ac8336d4c515854d7d279d40d66ec`.

Move exact ERJ2RKF1001X R12 B42.25,5.75/180 to B75.9,12.8/0 with
independent absolute pin transform(118.15-x,18.55-y) mm. Its power land
must touch the actual retained B VLED diagonal; no extra power lead or
hole. Retire only catalogued old B/In4 capture
`074449de-8b8d-5b72-82ff-e882badd68f5` and restore its original outside
contacts through unchanged main VLED. Add one ordinary0.20 mm B gate
lead76.4,12.8→75.75,14.5 mm to the actual retained PAIR07 gate body.
All other parts, source Cu, fields, numbered nets and profiles stay fixed.

Permit ignored native prototypes and exact qualification only: all source/
identity/local-pad/independent-transform/B-courtyard/Cu/contact/group proofs,
exact original104, stable independent replays, byte-exact parent inverse/
nine zone XORs, deliberate faults/source and native visual checks before
separate selection. No new hole, value/current/rule/width/clearance change.
All part/timing/power-sharing/electrical/thermal/stack/process/fit/independent
Gate A holds remain. Canonical19 stays fixed; fabrication is prohibited.
