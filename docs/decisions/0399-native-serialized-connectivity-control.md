<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0399: Compare serialized native connectivity for rejected RAM geometry

Date: 2026-12-07
Status: Accepted for ignored diagnostic fixtures only; no selection.

The original and proposed PAIR03.1 ground overlap have identical exact
native intersection polygon and area155297733535.5 nm², but RAM connectivity
reports a split. Four repeated refills and explicit CONNECTIVITY_DATA.Build
retain the discrepancy. Earlier source-only controls remain exact11 opens.
Before further geometry changes, compare save/reload/native DRC on the
existing proposed-only corrected recipe. This does not waive any native or
physical group, orphan, original-face or clearance failure.

Permit diagnostic PCB/profile files only under ignored build/fixed-routing-11-discovery/.
No staging board changes. Preserve every original raw Cu declaration,
footprint, profile, zone outline and nonconductor structure. Restore source
profiles after SaveBoard, then inspect the actual serialized ledger before
LoadBoard and compare fresh native groups/findings and filled geometry.
Explicitly label these diagnostic files unselected and record pcb_written
true in their control evidence. A changed counter alone is not progress;
all original199 groups/19845 attached source Cu, exact483 parts and104
findings, complete routing/replay/inverse/fault/source/visual gates remain
prerequisites to later selection. No source Cu retirement, rule change,
hardware-operation, process qualification or fabrication release follows.
