<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0434: Prefer a surface backbone with bounded plane access legs

Date: 2026-12-08
Status: Accepted for bounded ignored RAM geometry only; unselected.

The first seen In2 path reaches the opposite endpoint in94594 states but
splits GND6 and USB7;reject it without source change. Long new lateral signal
cuts on the existing supply/ground planes are the repeated failure mode.
Compare a full-supported-layer surface backbone from the source-preserving
33-item seen input: F/B lateral travel cost1;In1/In4 permit vertical access
only;In2/In3 lateral travel cost5 and at most twenty0.050 mm steps (1 mm)
since the most recent layer transition or real starting contact. This is a
bounded search preference/restriction,not a guarantee of plane preservation.

Keep weighted24/max2000000 states per direction,outer80/core320 costs,
at most ten new outer/six core bridge accesses and180 mm total signal.
Enforce the bridge via-count ceilings during search and full independent
geometry/drill/count audits after any found path. No dummy anchors,loops or
clearance/width/physical-span exceptions. All new0.20 Cu/full0.30/0.10 outer
or0.50/0.30 offset core captures,0.25 hole floor and unchanged edge rule
remain mandatory. Path-history pruning makes no completeness/optimality claim.

All current input and original197 groups/all20245 attached source Cu,483
fixed parts/profiles/faces,zero orphans and8 matching opens remain mandatory.
No original Cu retirement,part/pose/current/protection/default-off change.
Full exact104/replay/inverse/fault/source/visual and separate selection gates
remain. All541 historical centre-via and electrical/timing/thermal/process/
stack/fit/independent Gate A holds remain;fabrication is prohibited.

Preflight corrects the access-leg bound to actual Euclidean millimetres:
include diagonal steps and the actual finite-contact-to-grid start/end
leads;twenty grid hops alone would exceed1 mm on diagonal paths. The initial
hop-count variant is unselected research only. The length-bounded variant
must enforce1 mm inclusive at each candidate step and goal,with independent
actual geometry/count audits before any successor. No acceptance relaxation.
