<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0342: Freeze the R9 private capture and screen supported lower access

Date: 2026-12-02
Status: Accepted for bounded RAM restoration only.

The freed-PAIR08 R9 screen finds170 supply-connected, pad/courtyard-clear
poses and no direct/one-bend B gate template. At B79.3,16.85/0, bottom-only
graphs exhaust4913 coarse and21947 fine states. Keep these bounded failures.

Freeze mechanical/review/r9-bottom-gate-discovery-plan.json SHA-256
`181a6d1a44f3e9032c430f2411bc29eddedb395794dea3f89e031016665d33bb` before RAM omission.
Retire only the original four-via linear R9 supply leaf at32.75,11.75; its
only outside contacts are R9.1 and actual In1 source VLED polygon0. Retain
all19151 other Cu, every482 other pose and exact1k ERJ2RKF1001X R9.
The new power pad must touch the actual retained PAIR08 supply capture.
One obsolete centre microvia retires;541 original unsupported centres remain.

Screen supported B/In4 captures across the actual new R9 gate pad and all
actual PAIR04 gate pads/straps, including at most4 mm B fan-out per end.
Allow at most two B/In4 and two In3/In4 microvias, each0.30/0.10 mm, with
ordinary0.20 mm Cu/clearance and unchanged0.25 mm drill-edge policy.
Search B/In4/In3 within x76–82/y7.5–19 mm, steps0.05/0.025, at most15 mm
and100000 states/net/step. No new centre/mechanical via or hole exception.
Recheck original contacts before omission; source/new and mutual new Cu/
holes must pass. Require15 matching opens/all204 original groups/19151
retained attached Cu/GND197/VLED42/USB32/gate4/no orphans before freezing
any full PCB plan. All original exact104/replay/inverse/fault/source/visual,
part/electrical/process/fit/Gate A holds remain. No PCB is saved here.
