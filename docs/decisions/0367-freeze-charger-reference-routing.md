<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0367: Freeze the complete charger-reference candidate

Date: 2026-12-03
Status: Accepted for ignored PCB qualification only; unselected.

ADR0366's ordinary In3 replacement closes full CHARGER_EN2 and restores
APP47. The complete RAM state preserves all202 prior groups/all19161
original attached Cu,483 fixed parts,GND197/VLED42/USB33,gauge2,reference3,
13 matching native/physical opens and zero orphans. Source is exact14-open
SHA d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709.

Freeze mechanical/review/charger-reference-routing-plan.json before any
PCB write. Add103 ordinary0.20 mm tracks and four0.30/0.10 mm outer
microvias,35.14951205395885 mm conductor. No original retirement,part move,
new centre/mechanical/through hole,rule/profile/net/threshold/current change.
Actual source/target pads are U38.1 and R88.2; the full original R88/U41
group and both U38 ground contacts must remain intact.

Require exact104 native finding payloads, every raw source Cu/nonconductor
declaration/profile, all source/new/own-pad Cu and source/mutual drills.
Independent stable three-fill replays,inverse byte-identical14-open parent
and nine empty integer filled-zone XORs,fault controls,portable source/
canonical pin checks and native visual review precede separate selection.
The rejected112-item plan remains immutable and unselected. All analog-noise,
shunt-load/transient,electrical,return,current,thermal,stack/process/fit and
independent Gate A holds remain; no hardware or fabrication release claim.
