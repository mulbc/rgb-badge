<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0326: Screen gate pull-ups in the freed bottom cell spaces

Date: 2026-12-02
Status: Accepted for bounded read-only RAM placement discovery.

Selected17 source61744edf28774e07172df93846349c3878d422015775419193c4e5fbcfde31f7
moves PAIR09/R14/R30 to F and retires private selector/gate routes, changing
actual B placement and lower-layer obstacles. Recheck exact existing
Panasonic ERJ2RKF1001X R9/R13,1k1%, without substitution or changing
current/default-off limits. Read the cached ERJ drawing page4 and general
1005 lands page1: nominal1.0x0.5 mm body and the existing0.5 mm pad/gap/
width,1.5 mm outer-span pattern remain unchanged. Source PDF hashes:

- panasonic-erj-2026-11-07.pdf: `78825b819853a63f57cc18214f321d2f1da9dc205a7e58af7db18ae73563e378`
- DMM0000COL17.pdf: `fc707b230cce91d464bc3aaf1ed614fa5b412f40cbe7df7cab1541d2c164a882`

First screen R9 B77.15,11.55/0 degrees, placing pad1 at76.65,11.55 on
the actual retained VLED diagonal x+y=88.2. Screen R13 B76.95,18.7/0,
using the freed PAIR09 courtyard. Independently keep every other part and
all source Cu fixed. Require actual full B courtyards and every moved pad
against actual source Cu. Record old identities/numbered nets and original
supply contacts before any later omission. No source retirement, new Cu,
via, profile/rule/package change, PCB write or source selection in this stage.

If exact poses fail, permit centres within0.30 mm at0.025 mm increments,
with four cardinal angles. A clear placement alone is not a connection.
Any subsequent route needs separate exact original-contact/private-leaf
freezing and all205 prior groups/retained Cu,16 matching opens, GND197/
VLED42/USB32 and complete four-pad target gate, followed by the full exact104/
replay/inverse/fault/source/visual qualification gates. All546 historical
centre-via/electrical/timing/thermal/process/fit/Gate A holds remain.
