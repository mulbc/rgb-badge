<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0323: Preserve PAIR09's original ground capture bridge

Date: 2026-12-01
Status: Accepted for corrected bounded RAM discovery only.

ADR0322 eliminates all142 orphan Cu, but its fixed stage still has20 matching
opens and GND90/107 split. Retaining R30's shared ground tracks alone is
insufficient. The original four PAIR09 ground leaf/capture items connect
the bottom ground fill to the inner network; keep all four exact and attached.
No ground Cu may retire in the front-cell study. Moving the package to F
leaves room for this original B bridge without copper changes.

Preserve both prior frozen catalogues and rejected RAM evidence. Freeze
mechanical/review/pair09-front-ground-preserved-discovery-plan.json,
SHA-256 `1f09aa17b1975f9803d4ce51aeb51ba44c51698a40919dd1001869fb0155998c`, before corrected RAM omission.
Only271 typed items retire;19205 original source Cu remain. Retain all six
original ground bridge/capture items. Original contacts for the remaining
retired nets are unchanged and must be rechecked natively before omission.
The exact poses/template, old outside interfaces, four historical centre
retirements (546 remain held), supported new-via limits and ADR0321 bounds
remain. No new unsupported centre/current/profile/rule/package change.

Require every206 prior group, retained attached Cu, GND197/VLED42/USB32,
complete ROW18/selector3/gate4, zero orphans and17 matching opens before
any later full-plan freeze/PCB qualification. No PCB write or selection.
