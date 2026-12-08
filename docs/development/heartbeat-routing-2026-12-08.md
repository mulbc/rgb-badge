<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete heartbeat routing, 2026-12-08

The selected CAD board has nine matching native and independent physical
open connections, down from ten. U48.2 joins R103.1/U3.8/U47.4 on
DISPLAY_HEARTBEAT. All198 prior pad groups and20072 attached original copper
items remain intact, with all483 exact parts/poses/pads/fields, native types,
profiles and other declarations unchanged. There are197 groups on188 nets,
20245 Cu items and zero orphans. GND197, VLED42, USB33, APP47, VBUS8,
reference3, gauge2, reset5 and separate three-pad CC1/CC2 groups remain intact.

The173 additions contain145 tracks: one exact existing-rule0.12 mm/0.500 mm
U48.2 escape and144 ordinary0.20 mm tracks. Twenty-two0.30/0.10 mm outer
microvias and six offset0.50/0.30 In2/In3 mechanical cores use only supported
study spans. Track length109.480845124302 mm. No original Cu retires; no new
through/centre microvia, rule/current/protection/default-off change.

Ordinary centre, boundary and finite full-width cap access attempts remain
blocked at U48.2. The unchanged native profile already permits the exact
short DSF escape under ADR0051/0154. Rechecking it on the ten-open source
preserves every original group and attached conductor. The first ordinary
full continuation cuts VBUS, APP and protected-battery polygons; the In3
reverse route cuts USB and protected-battery groups. Both are rejected. The
explicit front-layer preference finds a complete source-preserving RAM join
after613866 expansions. Neither a local escape nor a reduced aggregate count
with broken source groups is selected. ADRs0412–0415 and the frozen ten-open
discovery checkpoint retain ten bounded studies. ADR0416 selects only the
complete heartbeat candidate.

The cached TI SN74LVC1G04 datasheet was rechecked, SHA
5322c1ab3cd3bd3f7af9c9bfa1c6139dad799d0968d9eea3ee2d84648ffc2e9e.
The DSF0006A4220597/B06/2022 land drawing on page31 specifies0.60 by0.17 mm
lands and0.35 mm pitch, matching the unchanged exact SN74LVC1G04DSFR
footprint. The manufacturer drawing was rendered and visually reviewed.
U48.2 remains the input and no pad/NC/function or package changes. Vendor
PDFs and rendered pages remain ignored and uncommitted.

The prototype and both independent three-fill replays reproduce SHA
6b4f116f7d78d1094c59dc79399172c7375d1b3a47f1cd3812dc8d48c1e97838.
Exact inherited104 native findings, full designed annuli independently of
unused-pad flashing, actual hole spans, two finite original contacts and
original APP/GND via faces pass. Inverse reconstruction removes only the173
additions, proves raw old Cu/nonconductor equality, then restores only the
original producer declaration order. Three fresh refills reproduce parent
SHA12ceb0352bea707b471ec2ba0da8de776be12bf270fb7ecb3001bfce3330859c,
all198 original groups, ten opens and nine empty exact integer zone XORs.
No filled-cache replacement or nonzero geometry tolerance is used.

All55 fault/drill controls,63 source commands, canonical pin/contract checks
and24 native before/after visual panels pass. The faults include actual
neck/access/core/terminal disconnections, an ordinary-width neck causing real
foreign-copper collision, narrow/bent/extended unlisted necks, original-Cu
changes, full designed annulus collisions and actual same-span hole proximity.
Ignored raw evidence: hardware/coupon/rev-a/build/heartbeat-routing/.
Public gate: `./tools/check-heartbeat-routing.sh`. Machine checkpoint:
mechanical/review/heartbeat-routing-checkpoint.json.

Selected commit9be58f21ee95bc4dd2441cfa0391090cf79a839f passes
[hosted validation48058400640](https://github.com/mulbc/rgb-badge/actions/runs/48058400640),
verified against the exact selected head.

Continue the nine remaining connections. These results establish CAD continuity
only. The board is unbuilt. All541 historical centre-microvia, controlled
stack/process, connector-fit, USB electrical/ESD/partial-power, analog/signal/
current/thermal qualification and independent Gate A holds remain. Fabrication
is prohibited.
