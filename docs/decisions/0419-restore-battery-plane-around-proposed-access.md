<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0419: Restore the battery plane around only proposed signal access

Date: 2026-12-08
Status: Accepted for bounded ignored RAM only; unselected.

Freeze the13-item proposed clear endpoint input under build/fixed-routing-9-
discovery/clear-endpoint-input-plan.json,SHA6035afba44e9afd1c6f4f09b75d3ebd2db113aa64f5e316591cb98ca8ea30875.
The source-only control isolates four battery pads/twenty original Cu while
the target-only control preserves all source groups. Both2345-pose access
screens reject all viable fills; six unchanged-source controls preserve all
source groups/Cu with54 empty integer zone XORs. No original Cu is retired.

Compare an explicit +BAT_PROTECTED_DRAFT return between actual split original
Cu/PAD groups around this proposed access. Use0.20 mm width/clearance,
0.025/0.050 grid,at most2000000 states per direction and20 mm new battery
conductor,four supported0.30/0.10 outer microvias/two offset0.50/0.30 In2/In3
cores. Full designed annuli/actual supported spans/0.25 hole clearance stay.
No new through/centre microvia, original pad/part/Cu/pose/profile change or
battery protection/switch bypass. This repairs an already intended same-net
connection; no source/cell/current/charge/LED/firmware/fail-safe setting changes.

The endpoint input is deliberately incomplete and unselected. Count no join
until all197 original groups/all20245 attached Cu and483 exact parts/profiles,
all original layer faces and zero orphans survive fresh fill. Restoration
alone remains9 opens and is not progress toward8. Only then permit an F-only
ordinary bridge between the actual source-attached front caps. A full8-open
successor still requires frozen finite/individual plane contacts, exact104,
replay/inverse/fault/source/visual and separate selection. All541 historical,
cell/thermal/stack/process/fit/electrical and Gate A holds remain; no fabrication.
