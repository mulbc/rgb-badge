<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0432: Screen a tiny exact-driver translation for supported clock access

Date: 2026-12-08
Status: Accepted for bounded ignored RAM geometry only; unselected.

The fixed-driver GCLK/LAT/SCLK forward graphs exhaust81/69/79 states in their
actual B-side pad pockets. A0.010 mm local direct-lead/supported0.30/0.10
In4/B capture screen finds zero clear capture positions for all three pads;
existing CHARGER_EN2 and column Cu obstruct them. Do not relax track/capture/
clearance rules or retire original conductors. The manufacturer pin drawing
and fixed exact RTQ package remain as reviewed in ADR0431.

Compare only U1 translations on a0.025 mm grid within plus/minus0.075 mm
X/Y (49 poses),unchanged orientation/side/MPN/local pads/fields. Every other
part and every original Cu stays byte/native-signature immutable. Screen
ordinary0.20 direct clock leads and full0.30/0.10 In4/B accesses around the
translated actual pads,with actual physical spans/0.25 hole floor. Require
all moved-pad external clearances,courtyards,all197 original pad groups/
20245 attached Cu,original faces,483 exact parts and9 native/physical opens
before any routing continuation. Zero direct-lead positions is a bounded
negative result,not a proof that every possible bent lead is impossible.

Any complete clock successor still requires ADR0431 signal/access bounds,
8 matching opens,all original groups/Cu,exact inherited104 (only explicitly
reviewed actual U1 internal-payload position transforms if applicable),
stable replay/lossless inverse/fault/source/visual checks and separate
selection. No source board write or new selected pose is authorized by this
screen alone. All electrical/timing/thermal/package E/G/process/stack/fit,
541 historical centre-via and independent Gate A holds remain;fabrication
is prohibited. This authorizes no original Cu retirement or safety change.
