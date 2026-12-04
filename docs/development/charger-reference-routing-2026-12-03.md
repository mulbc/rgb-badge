<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete fixed charger-reference continuation, 2026-12-03

The selected CAD source has13 matching native/independent physical open
connections. Exact LM4040A25IDBZT U38.1 joins R88.2/U41.5, preserving all202
prior pad groups and all19161 original attached conductors. All483 parts,
footprints,pads,nets,fields and poses remain exact. APP47/GND197/VLED42/
USB33/gauge2/full reference3 and zero orphan Cu pass. No source Cu retires.

TI LM4040 SLOS456Q manufacturer pin page4 and DBZ0003A land page54 were
rendered and visually rechecked from ignored cached PDF SHA
f43b6b6d3ecd51c8c90b70a7c4630c7e3140822b0073953ed2459df81b251c1c.
Pin1 remains cathode,pin2 anode and pin3's permitted anode connection stays
grounded. The local rotated1.3×0.6 mm lands retain2.1/0.95 mm spacings.
The2.5 V setting,shunt loading,charger limits and protection remain unchanged.

The preceding fixed-gauge B/In4 searches reach their bounds without a join.
Both retain all source groups/Cu and leave14 opens. Their forward raw search
counter was queried after refill without connectivity rebuild and showed a
stale zero; a separate rebuilt source audit and the corrected reverse report
both prove14. The frozen public discovery checker explicitly rejects that
zero as progress. U35's manufacturer pin/package recheck is still pending
the owner-supplied datasheet; no gauge route is adopted.

Bounded charger B/In4 and B/F searches also find no complete route. The
lower-inner eight-neighbour search finds a112-item route but refilling splits
the original47-pad application supply into41+6. It is rejected,despite a
physical charger join and unchanged original Cu. The exact rejected ledger
is frozen and remains unselected. Omitting each proposed In4 run isolates
the13-track run95.125,14.125–100.075,16.600 as the cause. Only that omission
restores all202 source groups; the other two leave APP41 and are rejected.

Replace those13 proposed tracks and their two proposed In3/In4 microvias
with ten ordinary In3 tracks between the actual retained proposed endpoints.
The complete plan keeps97 proposed Cu from the rejected plan and adds ten
In3 tracks. Its107 additions are103 ordinary0.20 mm tracks and four
0.30/0.10 mm outer microvias,35.14951205395885 mm total conductor. No new
core/through hole or source-hole exception is introduced. All new/source
drills clear the unchanged0.25 mm edge floor without projected exceptions.

The complete13-open RAM plan froze before the ignored prototype was written.
Three prototype fills and two independent three-fill replays yield SHA
88baa513344070a03a8d993b23ac318a14b6916b3f5b3f6002bf82be1e5788a7.
Native DRC retains exact inherited104 finding payloads under the unchanged
prior part transforms. Removing only107 additions recreates exact14-open
parent d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709
through three inverse fills,all202 original groups and nine empty integer
filled-zone XORs.

All48 controls pass:39 declaration/plan/DRC fault rejections,eight shared
hole controls and an actual too-close same-span new-microvia fault. Seven
actual native pad/lead/via disconnections cover the source pad,B and In3
leads and each of the four outer accesses. All56 portable source commands,
canonical circuit and pin checks pass. All six native copper layers were
viewed in before/after wide and detail panels,with107 additions highlighted.
72 raw visual artifacts and native evidence stay ignored under
build/charger-reference-routing/; discovery stays under
build/gauge-14-discovery/ and build/charger-reference-14-discovery/.

Run `./tools/check-charger-reference-routing.sh` for public native replay
gates. Selected14-open parent commit9da75ad2bf132f3856fb32b613d4c3047c5fb8b9
passes [hosted validation47164727632](https://github.com/mulbc/rgb-badge/actions/runs/47164727632).

Selected13-open commitca96f145e3155c3caf933a542763412a16a99244 also passes
[hosted validation47171040134](https://github.com/mulbc/rgb-badge/actions/runs/47171040134),
verified against its exact commit SHA.

Continue the13 remaining power,control and USB connections. Zero opens,
541 historical unsupported centre microvias and analog-noise/shunt-load/
transient,electrical/default-off,current-sharing,timing,thermal,bypass/
return,part,controlled-stack,via-in-pad,process,fit and independent Gate A
qualification remain unfinished. No board has been built or measured;
fabrication remains prohibited.
