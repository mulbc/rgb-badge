<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0396: Continue fixed-source routing from eleven opens

Date: 2026-12-07
Status: Accepted for bounded ignored RAM geometry studies only.

Use only the selected ADR0395 source, SHA
bcffb00931ea184d4c9c77291782ca59db1aad55e3cc97c931c650d61caeaa69.
Rank the eleven remaining disconnected nets by actual retained copper and
pad contact distance. Compare forward/reverse supported six-layer searches
on a 0.050 mm grid, ordinary 0.20 mm width/clearance, heuristic weight24 and
at most 2,000,000 expanded states per source group. This extends ADR0387's
sampling comparison to remaining non-USB signal/control and charger-sensor
nets. USB differential routing needs a separate coupled-pair plan, and the
gauge branch needs the pending manufacturer drawing before adoption.

Where a coarse source pocket exhausts, compare a bounded 0.005 mm local
ordinary-width access graph within 1.5 mm of the actual source pad, at most
100,000 queued points. Report native obstacles and any supported capture;
this is diagnostic geometry, not a complete join or a clearance relaxation.

No original conductor or part is removed, moved or altered. Supported outer
microvias remain0.30/0.10 mm, offset In2/In3 mechanical vias0.50/0.30 mm,
with0.25 mm hole-edge clearance and actual physical-span checks. No new
through or unsupported centre microvia. Full designed via annuli remain
obstacles independent of unused-pad flashing. A RAM proposal is bounded to
180 mm new signal and at most24 outer/12 core vias; no process claim follows.

Preserve all199 original pad groups/all19845 attached source Cu and exact483
parts/profiles. Every proposal must report native and physical opens, source
splits and orphan copper, including rejected routes. No partial join is
selected; a successor requires frozen finite original/plane contacts,
complete supply restoration, exact inherited104, stable replays, lossless
inverse, source/fault/visual gates and separate selection. Electrical, USB,
stack/fit, historical centre-via and Gate A holds remain; no fabrication.
