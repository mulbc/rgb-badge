<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0302: Frozen complete front-row cell prototype

Date: 2026-11-24
Status: Accepted for ignored PCB qualification only; not source selection.

The ADR0300 native RAM search finds a complete20-open cell after208760
states, preserving all210 original groups and19256 retained attached Cu,
GND197/VLED40/gate4/ROW18/selector3, zero orphans. Its real11.803253253 mm
power bridge uses two supported lower outer microvias aligned at74.25,
15.20 mm and one supported0.50/0.30 mm In2/In3 buried via at74.75,15.00.
The proposed bridge report SHA-256 is
`8860bab29e0f6c68d0d5041855a62f79ef3ff13aa1db3949a1267b1fa5972759`.

Freeze `mechanical/review/front-row-cell-routing-plan.json` SHA-256
`8e5bebfbb8971488d11b39d374641f9c2f275136cb5baa1fb63fabf50b871d77` before any PCB write. It contains the exact three original front
poses,111 typed prospective retirements/original outside contacts and219
deterministic typed additions: ten fixed,50 row,106 selector,53 supply
bridge. Eight new holes are seven supported outer microvias and one
supported mechanical centre; no new centre microvia or through via.
Source22 hash/profiles and every other declaration remain immutable.

Permit only ignored build prototypes, stable native refill/replays, full
native CLI DRC and independently audited source/identity/pad/hole/group/
Cu/contact checks. The six original intrinsic PAIR05 pad-pair findings
may compare under its independently specified B180-to-F270 transform;
no external finding, clearance, part or rule waiver is permitted.
Require exact original104, inverse byte-exact source/all nine zone XORs,
deliberate faults/source guards/native visual review before any separate
selection decision. The canonical22-open board remains unchanged until
all required qualification evidence passes. No fabrication release.
Part/current-sharing/timing/electrical/thermal/stack/process/fit and
independent Gate A holds remain. These are CAD calculations, not bench
measurements or a working-board claim.
