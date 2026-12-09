<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# R12 gate restoration —18 opens

Selected CAD source: `led-r12-gate-routing-trial-114mm`, SHA-256
`4db2f9aaeae8bffb0bf4a45946a0ae8c7b59a8f256ab964cb46d4148c8dabf0c`.
The [frozen plan](../../mechanical/review/r12-gate-clean-plan.json) and
[checkpoint](../../mechanical/review/r12-gate-routing-checkpoint.json)
record the exact change and raw-evidence hashes. These are native CAD
calculations on unbuilt coupon Rev A, not bench measurements.

Move exact Panasonic ERJ2RKF1001X R12,1k1%, from B42.25,5.75/180 degrees
to B75.9,12.8/0 degrees. Independently transform each pad in integer units
by (118150000−x,18550000−y). The power land at75.4,12.8 contacts the actual
unchanged VLED diagonal. One0.20 mm B lead from76.4,12.8 to75.75,14.5
joins the real PAIR07 gate body, restoring its four-pad gate group.

Catalogue original contacts before retiring the two obsolete supported
outer microvias at42.75,5.75 and the redundant In3 spur. Exact collinearity,
endpoint projection and equal width prove the spur is contained in the
unchanged longer In3 source track. Keep both external source vias fixed.
The first two plans/prototypes are rejected: each has105 findings, adding
a dangling via or track. Neither new finding is waived. Their immutable
plans remain in source; raw rejected prototypes stay ignored.

The corrected source has18 matching native/physical opens,206 groups/
188 nets, all207 prior groups,19475 retained attached Cu and19476 total
Cu. Main GND197/VLED41/USB32 and zero orphans are preserved. All483 part
identities, all482 other poses, local packages/pins/fields, nonconductor
declarations, widths/clearances and profiles pass exact checks. No new
hole is added. Full B courtyards against220 other parts and actual new
Cu/moved-pad clearance pass. Native DRC has exactly the inherited104.

Four stable prototype fills and two independent three-fill public replays
produce identical selected bytes. Three inverse fills recreate the exact
19-open parent, all207 groups and nine empty integer zone XORs, with exact
104 findings.35 deliberate faults are rejected, including three actual
native pad/lead/retained-power disconnections and two courtyard controls;
eight shared hole controls pass. All46 source commands and direct canonical
native verification pass. All nine native B/In3/In4 before/after panels
were viewed;51 review artifacts and other raw evidence stay ignored under
`hardware/coupon/rev-a/build/r12-gate-routing/`.

The public generator/checker/portable/guard tools and shell wrapper replay
the checkpoint. Hosted checks include the new plan and source triplet.
KiCad10.0.6/bundled Python3.9 generated native evidence. Prior19-open hosted
checks passed at46668373472/46668352520. No hardware was built or measured.

Zero opens remain unfinished.550 unsupported historical centre microvias,
part/current-sharing/timing/return/electrical/default-off/thermal/stack/
process/fit qualification and independent Gate A remain unresolved.
Restoring CAD gate continuity does not establish default-off operation.
Fabrication is prohibited.

Both hosted source checks for committed checkpoint
`bc820b79881c6f3c1c52c0348527524d609cfd9b` passed:
[46672542055](https://github.com/mulbc/rgb-badge/actions/runs/46672542055),
[46672515162](https://github.com/mulbc/rgb-badge/actions/runs/46672515162).
