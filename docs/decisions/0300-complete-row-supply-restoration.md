<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0300: Restore supply after the complete row and selector

Date: 2026-11-24
Status: Accepted for bounded complete-cell RAM continuity discovery.

The exact first ROW04 path reaches all18 row pads but splits VLED into
real six-/34-pad groups. Keep the exact ADR0279 cell/111 prospective
omissions, original frozen ROW conductors and proved original selector.
Verify this RAM input has21 matching opens with only the original VLED
group split, GND197/gate4/ROW18/selector3, all19256 retained source Cu
attached/no orphans. Check every input new Cu and mutual/source hole;
no partial21-open input is selected.

Search an actual VLED bridge between existing Cu/PAD members of the real
six-/34-pad groups on all six layers. Keep x72..90/y7..22 mm,18 mm new
ordinary0.20 mm conductor,0.050 mm/300000 states then0.025 mm/300000 if
needed, at most16 complete candidate rejections. Use at most eight new
physical holes: supported0.30/0.10 mm outer microvias F/In1,In1/In2,
In3/In4,In4/B and supported0.50/0.30 mm mechanically drilled In2/In3
buried vias. Supported aligned outer pairs may be traversed together.
No new centre microvia, through hole, unsupported/mechanical aligned
stack waiver, extra source retirement, part/rule/current/profile change.

Each complete bridge must independently pass all source/mutual Cu/drill
checks and native20 matching opens/all210 original groups, VLED40/GND197/
gate4/ROW18/selector3,19256 retained attached source Cu/no orphans. This
is continuity only; longer shared power copper requires later electrical/
thermal/current-sharing review. Separate frozen PCB qualification and
original DRC/replay/inverse/fault/source/visual/part/stack/process/fit/
independent Gate A holds remain. No PCB write; fabrication prohibited.
