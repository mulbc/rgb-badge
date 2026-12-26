<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete front ROW04 cell —20 opens

The selected KiCad source is `led-front-row-cell-routing-trial-114mm`,
SHA-256 `8ca8973d57861df767efb6a6074d0f5d1b93e22daf4ccf5e9e859211998fb78d`.
The [frozen plan](../../mechanical/review/front-row-cell-routing-plan.json)
and [qualification checkpoint](../../mechanical/review/front-row-cell-routing-checkpoint.json)
record exact inputs, results and raw evidence. This is native CAD continuity
on an unbuilt coupon Rev A, not bench or electrical qualification.

PAIR05, R10 and R26 move to the coordinated front cell established in the
[discovery record](front-row-cell-discovery-2026-11-24.md). Exact original
values, manufacturer identities, field/pad UUIDs, package geometry and
numbered nets survive; PAIR05's trial value remains unapproved. All480
other placements and every serialized non-conductor declaration match
the independently generated expected source poses. Absolute pin transforms
are checked separately from native footprint manipulation.

Exactly111 original private conductors retire after original outside
contacts are catalogued:106 selector items, two package gate straps,
two old B row-leaf tracks and R10's old direct B/In4 supply capture.
All19256 retained source Cu stay unchanged and attached. The219 typed
additions comprise ten fixed cell items,50 row,106 selector and53 supply
bridge items. Net-label declarations are checked before native import can
repair them. Full ordinary0.20 mm Cu, actual front courtyards and unchanged
source/mutual0.25 mm drill policy pass.

The first real row route restored ROW18 but divided VLED into six-/34-pad
groups. That partial result was rejected. After the real selector is
included, a supported supply search reaches the actual source ports after
208760 states. Its11.803253253 mm power bridge passes native full-cell
continuity, with lower supported microvias aligned at74.25,15.20 mm and
one0.50/0.30 mm mechanically drilled In2/In3 transition at74.75,15.00 mm.
No new centre microvia or through hole is used. Actual source/new Cu and
holes include both restored row and selector throughout the final screen.

| Acceptance evidence | Result |
| --- | --- |
| Native/independent physical opens |20/20 |
| Every original physical group preserved |210/210 |
| Final groups/nets |208/188 |
| Main GND/VLED/USB pads |197/40/32 |
| Complete ROW/selector/gate pads |18/3/4 |
| Retained attached source Cu/orphans |19256/0 |
| Original DRC findings |Exact104, six intrinsic PAIR05 pairs transformed |
| Prototype/replay fills |Four stable; two independent three-fill replays |
| Inverse source |Three exact source hashes, all210 groups, nine empty integer zone XORs |
| Fault/policy controls |46 rejected faults, eight hole controls, two courtyard controls |
| Actual native disconnections |Seven terminal-separation controls |
| Workflow source checks |All44 pass |
| Native visual review |Before/after wide/detail, all six layers |

KiCad10.0.6 and its bundled Python3.9 run the native gates. Raw prototypes,
reports, inverse, faults, source logs and72 rendered review artifacts are
ignored under `hardware/coupon/rev-a/build/front-row-cell-routing/`.
Project metadata expanded by native saves is replaced with the exact frozen
source profiles after generation; profile bytes are independently checked.
The direct canonical triplet passes again with unchanged hashes.

The public generator, checker, portable plan gate and fault suite are
`tools/generate-front-row-cell-routing.py`,
`tools/check-front-row-cell-routing.py`,
`tools/check-front-row-cell-plan.py` and
`tools/test-front-row-cell-guards.py`; the shell wrapper runs the complete
native suite. Hosted source checks include the new frozen board and plan.

The immutable22-open source remains available. The selected source retains
550 unsupported historical centre microvias; current/protection/default-off
limits remain unchanged. The new shared supply bridge needs electrical,
current-sharing, thermal and return review. Trial-package, timing, controlled
stack/process/assembly/optical/fit and independent Gate A holds remain.
Zero opens are unfinished. Fabrication is prohibited.

The source-selection commit `5eed6668ed67ac302043687103641f6e814934e1`
passes both hosted checks: [Host software](https://github.com/mulbc/rgb-badge/actions/runs/46663378807)
and [Host software](https://github.com/mulbc/rgb-badge/actions/runs/46663354641).
The next additive PAIR07 study uses the new actual supply port; the
selected20-open source remains fixed during that discovery.
