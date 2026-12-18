<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0306: Frozen additive PAIR07 supply prototype

Date: 2026-12-01
Status: Accepted for ignored PCB qualification only.

The source20 native screen restores PAIR07.4 with two0.20 mm tracks and
one supported0.30/0.10 mm B/In4 microvia at74.675,15.550 mm. The exact
route is B74.825,15.650→74.675,15.550, then In4→74.250,15.200, joining
the real retained source via. Calculated conductor length0.730845452 mm.
Native19/19, all208 original groups,19475 retained source Cu, GND197/
VLED41/USB32/no orphans pass; all parts and source items stay fixed.
Discovery SHA `66519f24dd0af647eaca43823461f898ad086c200f4583f08a1be7972740e6af`.

Freeze the three typed additions/deterministic UUIDs and exact original
source-contact catalogue in `mechanical/review/pair07-supply-routing-plan.json`
before any PCB write. Record its hash below. No source retirement, part,
profile/current/rule/width/clearance change or new centre/through hole.
Permit ignored prototypes only after that freeze, requiring stable native
refills, exact original104, full source/identity/group/Cu/hole/contact proof,
independent replays, byte-exact inverse/all nine zone XORs, deliberate
fault/source and native visual checks before any separate selection.

The canonical20-open source stays immutable throughout qualification.
550 historical unsupported centre microvias and every part/current-sharing/
timing/electrical/thermal/stack/process/fit/independent Gate A hold remain.
No fabrication release and no working-hardware claim.

Frozen plan SHA-256: `789a93696e73d9dcce4f5bb49d03477405802e9ee5cc66693e070032023030c8`.
