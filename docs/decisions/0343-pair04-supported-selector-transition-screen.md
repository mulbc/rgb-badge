<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0343: Screen a supported full selector transition for the clear front cell

Date: 2026-12-02
Status: Accepted for independent read-only RAM geometry screening.

ADR0342 preserves all204 groups/19151 retained Cu in its fixed RAM state.
It finds164 legal pull-up captures, but zero target-pad captures; a4 mm
ordinary B fan-out from all PAIR04 gate pads exhausts6779 states without a
legal supported lower capture. Preserve these bounded failures. Canonical16
remains unchanged; the separately clear three-part front placement remains
prospective, without approved restoration or further retirement.

For that front alternative, independently screen a ROW_SEL_03 full-depth
cohort near B89.5,9.55, within x88–92/y8–12 at0.025 mm refinement if needed.
Keep all19155 source Cu, every existing part/pose and source profiles fixed.
The cohort has aligned F/In1/In2 and In3/In4/B0.30/0.10 supported outer
stacks at a common XY. A separate0.50/0.30 In2/In3 mechanical via is offset
at least0.50 mm, joined by two ordinary0.20 mm inner links. No centre
microvia or aligned mechanical-to-outer hole exception is allowed.

Check all foreign source Cu and actual source holes, every mutual new-hole
pair and unchanged0.25 mm drill-edge floor. Disjoint projections apply only
to supported spans; exact adjacent alignment applies only to same-net outer
stacks. No PCB write, source omission, new source selection or fabricated
qualification. Any complete front restoration needs separately frozen exact
original selector/row/supply branch catalogues, actual retained controller
ports, all204 prior groups/retained Cu,15 matching opens and the full exact
104/replay/inverse/fault/source/visual gates. All original release holds remain.
