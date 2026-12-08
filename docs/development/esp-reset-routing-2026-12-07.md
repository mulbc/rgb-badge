<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete reset routing, 2026-12-07

The selected CAD study has ten matching native and independently calculated
physical open connections, down from eleven. The reset net joins C5.1, R43.2,
TP2.1, U3.3 and U51.3. All199 prior pad groups and all19845 attached original
copper items remain connected. All483 exact parts, pad assignments, poses,
fields, profiles and other nonconductor declarations remain fixed. There are
198 groups on188 nets and20072 copper items, with zero orphans. Main GND197,
VLED42, USB33, APP47, VBUS8, reference3, gauge2 and separate CC1/CC2 groups
of three pads remain intact.

The plan adds227 conductors:208 ordinary0.20 mm tracks, sixteen supported
0.30/0.10 mm outer microvias and three offset0.50/0.30 mm In2/In3 mechanical
cores. Conductor length is97.222922584560 mm, consisting of86.294908021763 mm
ESP_EN,8.021126192048 mm GND and2.906888370750 mm APP. No original conductor
retires, no new through or unsupported centre microvia is added, and no
clearance/current/protection/default-off setting changes.

The initial reset path cut existing supply polygons. Serialized diagnostic
controls confirmed real lost contacts rather than a stale connectivity count.
The accepted correction restores the original PAIR03/PAIR02 ground connection,
adds a real In2/In3 ground return, preserves original APP layer faces, and
replaces only proposed signal barriers. A244-addition candidate preserved all
pad groups yet lost27 original ground conductors plus four proposed items;
it is rejected and frozen as an actual orphan/via-face fault fixture. The
healthy186-addition partial input preserved every original group and conductor
but closed no connection. An ordinary reverse weighted bottom-layer search
then found41 tracks after31230 expansions, completing the227-item candidate.
The original closed-set label on that experiment was inaccurate: its pop
guard was absent. No optimality claim is made. ADRs0399–0410 record bounded
controls and proposed-only corrections; ADR0411 selects the complete result.

Manufacturer review uses the ignored TI SN74LVC1G11DRYR datasheet,
SHA ffd953703273b43844eae23cfbf31cfc801a3b9443f2c863d49dde62f5a9232b,
pin3 B input and DRY package drawing/lands on pages31–32; the official
Espressif ESP32-S3-WROOM-1/1U v1.8 PDF,
SHA27d71971da07c280c6068d08c74720d1a25b8f20cf8494dc1765bdd28d40d435,
EN pin3 on page11 and module lands on page46; and the Panasonic ERJ drawing,
29 May2025, page4,
SHA78825b819853a63f57cc18214f321d2f1da9dc205a7e58af7db18ae73563e378.
All parts and packages stay unchanged; vendor material remains ignored.

Three prototype fills and both independent three-fill replays reproduce SHA
12ceb0352bea707b471ec2ba0da8de776be12bf270fb7ecb3001bfce3330859c.
Native findings match the inherited104 exactly. Full designed capture annuli
are checked independently of unused-pad flashing; physical drill spans,
twelve finite original contacts, three individual original/current plane
witnesses and original APP/GND via faces pass. The inverse removes only the
227 additions, proves raw original Cu/nonconductor equality, and restores only
the producer's declaration order. Three fresh refills each reproduce parent
SHA bcffb00931ea184d4c9c77291782ca59db1aad55e3cc97c931c650d61caeaa69,
all199 original groups, eleven opens and nine empty exact integer zone XORs.
No filled-cache copying or geometry tolerance is used.

All53 fault/drill controls,61 portable source commands, canonical pin-map
check and24 native before/after visual panels pass. Controls include real
signal/access/core/ground/supply disconnections, the rejected original ground
face, full capture collisions and same-span hole proximity. Ignored evidence
is under hardware/coupon/rev-a/build/esp-reset-routing/. Public validation:
`./tools/check-esp-reset-routing.sh`. The machine checkpoint is
mechanical/review/esp-reset-routing-checkpoint.json.

Selected commit4159f367a2a65ec23c7fa8d4f45c5829d94a4ca6 passes
[hosted validation47926310690](https://github.com/mulbc/rgb-badge/actions/runs/47926310690),
verified against the exact selected head.

Continue the remaining connections. This is CAD continuity evidence only.
All541 historical centre-microvia, controlled stack/process, connector fit,
USB electrical/ESD/partial-power, analog/signal/current/thermal qualification
and independent Gate A holds remain. This board is unbuilt and fabrication
is prohibited.
