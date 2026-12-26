<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0311: Retire the redundant R12 supply spur

Date: 2026-12-01
Status: Accepted for corrected RAM and ignored PCB qualification only.

Reject the second R12 prototype: it has the original 104 findings plus a
new dangling-track finding on 2372d8bf-5587-53ee-90ab-67d251dd0cf6.
Preserve both earlier plans and ignored prototype evidence. Selected19
remains unchanged; no new finding is waived.

The complete before-omission catalogue proves the spur is a same-width,
collinear capsule subset of retained In3 VLED track
061f3f6c-048d-52ec-8bcb-3842223bae8c. Exact integer cross products and
endpoint projection bounds establish containment. Keep that longer track
and both outside source vias fixed. Retire only this redundant spur and
the two previously catalogued outer microvias. No other copper retires.

Freeze mechanical/review/r12-gate-clean-plan.json SHA-256
`c94351239fcf831e9655389e1ea3d521077da00a7c395550592a71ea080a0a93` before corrected PCB writes.
The exact R12 pose, pin transform and one gate lead remain unchanged.
Require RAM18 opens, all207 prior groups,19475 retained attached source
copper items,19476 total copper items and no orphans. Then require exact
original104 findings, source contacts, native clearances/courtyards,
independent replays, byte-exact inverse/nine zone XORs, fault controls,
source checks and native visual review before separate selection.

No new hole, part substitution, current/profile/rule change or unsupported
centre-via retirement. All550 historical centre-via and Gate A fabrication
holds remain. This is CAD continuity work, not fabrication release.
