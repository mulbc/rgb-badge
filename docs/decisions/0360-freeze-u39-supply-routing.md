<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0360: Freeze the complete additive U39 supply candidate

Date: 2026-12-03
Status: Accepted for ignored PCB qualification only; unselected.

ADR0359's complete RAM candidate joins U39.5 to retained main supply Cu:
34 ordinary0.20 mm tracks, two0.30/0.10 mm outer microvias aligned at
57.950,17.700 and one offset0.50/0.30 mm buried In2/In3 via59.550,17.900.
Total conductor9.490257227199532 mm. No source retirement or part move.

Freeze mechanical/review/u39-supply-routing-plan.json before any PCB write.
Source SHAfc72f7fa113a17587079bb4246e469127f5deba2f77c2e63c0662c7f3e4a2694;
all203 prior groups/all19124 original Cu stay attached, GND197/VLED42/USB33,
14 matching native/physical opens and zero orphans. Actual goal is original
main-connected In2 conductor86d411d2-90b1-5b32-9e91-a64bf89c470f.

Require exact unchanged104 native finding payloads, all raw original Cu and
nonconductor declarations/profiles, source/own-pad/new mutual clearance and
unrelaxed source/new holes. Independent three-fill replays and inverse to
the exact15-open parent, nine empty integer filled-zone XORs, fault guards,
portable source/canonical pin checks and native visual review precede
separate selection. Preserve exact U39/C50/C51 and all programming/output
groups, sensor locality and thermal reservation. All electrical,bypass,
thermal,current,protection,process,fit and independent Gate A holds remain.
Fabrication and hardware-performance claims remain prohibited.
