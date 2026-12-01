<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0320: Screen a front-side PAIR09 cell placement

Date: 2026-12-01
Status: Accepted for read-only native geometry discovery.

ADR0319's exact bottom pose has no clear supported supply capture among
sampled positions within0.65 mm of its power pad. The search stops before
routing any complete cell; no17-open successor is inferred. Keep source18.

Screen only exact existing PAIR09/R14/R30 on F at respectively83.4,20.1/
270 degrees,83.1,22.1/0 degrees and83.7,17.9/0 degrees. These positions
translate the earlier complete front-cell pattern by7 mm along the board.
Verify actual source identities/pins first, preserve all package geometry,
fields and numbered nets, and keep all source Cu and other480 parts fixed.
Use native actual F courtyards and all moved-pad clearance against source
Cu/pads, including actual other-side spans. No source retirement, added
conductor/hole, current/rule/profile change, PCB write or source selection.

A clear placement alone is not a route. Any later coordinated restoration
needs its own exact original-contact catalogue and ADR, full17 matching
opens/all206 groups/retained attached Cu, and every original exact104/
replay/inverse/fault/source/visual/qualification/Gate A gate. No fabrication.
