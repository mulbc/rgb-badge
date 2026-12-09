<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0347: Restore ROW03 through its actual retained upper port

Date: 2026-12-02
Status: Accepted for bounded RAM restoration only.

The corrected fixed cell and offset cohort pass all Cu/hole checks and
preserve GND197/VLED42/USB32 and all retained source Cu. Its unconnected
cohort is explicitly orphaned: native18/physical17 is an incomplete stage,
not an accepted reduction. ROW/selector still need restoration.

ROW F-only searches exhaust39365 coarse states and hit100000 fine states.
F/In1 searches exhaust85266 coarse states and hit100000 fine states when
forced to the old source through-hole at81.25,10.15. Both endpoint and new
upper capture are individually clear, but original MODE_BOOT_N/LED_SOUT
Cu cages that path. No original control Cu is moved, omitted or waived.

The same original ROW03 group has an actual retained F/In1 capture
397dd447-a599-5acf-95db-f961406137bc at74.7,8.45. Freeze its source identity
and original raw signature in
mechanical/review/pair04-front-row-port-discovery-plan.json SHA-256
`da865d2cb08d66cfb3d95b6ce684613b3c0796f8e475922b8b9f876b80b53ab2`. Extend only the ROW search
left bound to72 mm and target this actual In1 capture. The old through-hole
must remain attached to the restored original group, with every original
Cu interface and all204 original pad groups preserved. An alternative port
is not permission to abandon the original source conductors or dangling ends.

All other109 retirements/19046 retained Cu, exact poses/fixed conductors,
selector cohort/junction, max8 outer microvias/one offset mechanical core,
25 mm per-net/node/step bounds and exact15-open/full-group/exact104/later
qualification gates remain unchanged. No PCB write, source selection,
current/default-off/profile/rule/package/pin change or fabrication release.
