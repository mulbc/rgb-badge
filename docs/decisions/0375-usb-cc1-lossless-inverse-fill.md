<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0375: Prove and reconcile lossless inverse filled-polygon representation

Date: 2026-12-04
Status: Accepted for validation only; candidate remains unselected.

The corrected0374 prototype has12 matching opens and exact104 inherited
native findings. Its inverse retains every original declaration, conductor
and201 pad groups. Native refill removes two redundant collinear vertices
from In3 USB zone52361cb6-e447-5a7a-8fab-433f1b57c9c9:20725 becomes20723.
All nine exact integer filled-polygon symmetric differences are empty.
The raw inverse is therefore not byte-identical to its parent. Do not
report raw refill byte equality or change the frozen parent to conceal this.

Require three stable raw inverse refills,13 matching opens,all201 groups,
all original conductor signatures and nine empty exact integer polygon XORs
on each refill. Preserve the raw inverse file/hash. Only after these proofs,
restore the parent's filled-polygon representation using native polygon
setters and save once. Require resulting bytes to equal the frozen parent
and exact104 native findings. Record raw and reconciled hashes separately.
No nonzero area difference,track/pad/zone declaration change or rule waiver
is allowed. This narrows the earlier inverse-byte requirement to lossless
representation reconciliation backed by geometric and raw-byte evidence.
All remaining replay,fault,source,visual and separate selection gates remain.
No electrical qualification or fabrication release follows from this check.
