<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0316: Screen lateral PAIR09 offsets with actual gate contact

Date: 2026-12-01
Status: Accepted for bounded RAM discovery only.

ADR0315's six offsets retain the gate contact, but its first pose overlaps
PAIR07's courtyard and the other five place ROW08 copper too close to the
unchanged original gate-body capture. Reject all six; no clearance waiver.

Extend only the RAM-only PAIR09 centre to x74.950–75.750/y17.975–18.100 mm
at0.025 mm steps, orientation0. Preserve the exact twelve-item original
contact catalogue and every outside junction. A lateral offset may keep
actual contact with the gate-body capture while clearing both its foreign
ROW08 pad and the neighbouring courtyard. Require every moved pad and
actual B courtyard against all retained source Cu and parts. All ADR0314
restoration/hole/width/bounds and full17-open/group-preservation gates remain.
No PCB write, source selection or fabrication release.
