<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0350: Escape to the clear side of the original selector traces

Date: 2026-12-02
Status: Accepted for bounded RAM-only restoration.

The proposed R25-centred upper capture is rejected: original In1 ROW_SEL_00
track de96a271-92f1-5663-beaa-4f8a0e5658a4 crosses y7.6. The source front
layer also has large retained signal walls between the cell and eastern
cohort. Preserve every source trace and the frozen failed proposals.

Freeze mechanical/review/pair04-front-selector-surface-discovery-plan.json
SHA-256 `ca8c6766702f1d9b52f4d69e59f0f0d55ec05b01799412b5fa8c80d11b9276f7`. Keep all109
retirements/19046 retained Cu, three exact poses, successful15-item row replay,
power capture, offset mechanical cohort and controller junction. Relocate
only the planned new selector F/In1 capture to88.2,11.75, below the retained
In1 selector backbones. Connect the actual front selector branch with at
most8 mm ordinary F Cu, using the scoped template via86.6,6.8 and88.2,6.8
or bounded equivalent. This goes around the existing/new ground/driver pads,
without changing them or adding an own-pad clearance exception.

If needed refine capture XY within x87.9–89.3/y11.75–12.5 at0.025 steps,
with actual F branch contact and every source/mutual Cu/hole guard. Keep
nine maximum outer microvias and one offset mechanical core. Complete
selector In1/B routing under the original25 mm total per-net bound and all
existing node/step limits. Require15 matching opens/all204 original groups/
19046 retained attached Cu/GND197/VLED42/USB32/row18/selector3/gate4/no
orphans, then every original exact104/replay/inverse/fault/source/visual gate.
No PCB write, current/profile/pin/package/default-off change, source selection
or fabrication release is authorized.
