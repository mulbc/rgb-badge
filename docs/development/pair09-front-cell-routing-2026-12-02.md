<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete PAIR09 front cell —17 opens

Selected CAD source: `led-pair09-front-cell-routing-trial-114mm`, SHA-256
`61744edf28774e07172df93846349c3878d422015775419193c4e5fbcfde31f7`.
The [frozen full plan](../../mechanical/review/pair09-front-cell-routing-plan.json)
and [checkpoint](../../mechanical/review/pair09-front-cell-routing-checkpoint.json)
record the exact change and evidence hashes. Native CAD calculations and
checks apply to unbuilt coupon Rev A. No hardware was built or measured.

Move PAIR09 to F83.4,20.1/270 degrees, exact Panasonic ERJ2RKF1001X R14
to F83.1,22.1/0 and ERJ2RKF1003X R30 to F83.7,17.9/0. Preserve every
package/pin/field identity and other480 pose. Independent integer pin
transforms and exact expected nonconductor declarations guard the native
flips; the trial PAIR09 package remains unapproved for fabrication.

Retire only271 fully catalogued private Cu, including all120 old gate Cu and
the obsolete142-item selector branch. Keep all six original shared ground
bridge/capture items. The earlier135-item retirement split GND90/107 and
left142 orphan Cu; the275-item variant removed those orphans but still split
ground. Both are rejected and their exact plans remain frozen. The corrected
271-item retirement preserves19205 original Cu and every outside source
junction. Four obsolete unsupported centre microvias retire;546 remain held.

Add25 exact Cu:19 ordinary0.20 mm tracks and six supported0.30/0.10 outer
microvias. No new centre or mechanical hole. The ROW front-only coarse
screen exhausts25868 nodes, and its fine screen reaches100000 without a
route. The supported F/In1 escape succeeds in968 coarse nodes. Selector
routing succeeds in1578 coarse nodes with an aligned F/In1/In2 stack;
the rejected too-close staggered pair receives no hole-clearance waiver.

The new VLED upper capture contacts the original In1 filled polygon2 in
zone566adf1a-30fb-5b01-a217-ee87a01be9a9. Original retained Cu witness
abc1bfc8-0dc5-5a66-9b6b-b25d215f4a70 and the new capture touch the same
actual current filled polygon, independently proving the power-plane entry.
The row and selector leads touch actual original retained source Cu.

All206 original pad groups and19205 retained source Cu stay attached:
17 matching native/physical opens,205 groups/188 nets, GND197/VLED42/
USB32, ROW18/selector3/gate4, zero orphans. All483 identities, source
profiles, actual265 front courtyards and every changed Cu/moved pad pass.
All original/new drill pairs pass the unchanged0.25 mm policy, with only
supported disjoint spans and two supported aligned outer stacks.

Four prototype fills and two independent three-fill public replays have
identical selected bytes. Exact inherited104 finding payloads pass under
only the independently verified PAIR09 own-pad transform and preceding
approved transforms. Three inverse fills recreate the exact18-open parent,
all206 groups, nine empty integer zone XORs and exact104.49 fault rejections,
eight shared hole controls and two courtyard controls pass. Ten actual
native disconnections include the power plane, shared ground capture,
row/selector accesses and real pad/lead removals. All49 source commands
and direct canonical native/DRC/inverse verification pass. All12 native
wide/detail before/after panels were viewed;72 raw review artifacts remain
ignored alongside all native evidence under
`hardware/coupon/rev-a/build/pair09-front-cell-routing/`.

Run `./tools/check-pair09-front-cell-routing.sh` from the repository root to
replay the public native gates. The hosted source workflow includes the full
plan/triplet and discovery scope. Prior discovery checks at commit3454a3e
passed [46677349952](https://github.com/mulbc/rgb-badge/actions/runs/46677349952)
and [46677329788](https://github.com/mulbc/rgb-badge/actions/runs/46677329788).
The second independent replay initially could not execute because automatic
approval review hit a usage limit; it resumed through normal review on
December2 and passed. No approval check was bypassed.

Zero opens are unfinished. R9 and R13's gate pull-ups remain open. All546
historical unsupported centres and electrical/default-off/current-sharing/
timing/thermal/part/controlled-stack/via-in-pad/process/fit qualification,
plus independent Gate A, remain unresolved. Fabrication is prohibited.

Selected17 source commit2f9b683 passes hosted checks [46919684802](https://github.com/mulbc/rgb-badge/actions/runs/46919684802) and [46919661818](https://github.com/mulbc/rgb-badge/actions/runs/46919661818).
