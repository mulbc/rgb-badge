<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0381: Resolve the LED latch's small ordinary-width access graph

Date: 2026-12-04
Status: Accepted for bounded RAM-only local screening.

The0378 forward LED_LAT graph exhausts299 states; reverse reaches its
600000-state bound. Neither produces a join or any selected Cu. Before
considering a width or placement change,check whether coarse sampling
misses a legal ordinary-width local capture near the fixed U1.27 pad.

Use an exact native0.005 mm eight-neighbour local B.Cu graph from actual
U1.27,x83–84.5/y8–10 mm,at most100000 expanded states. Require0.20 mm
track width/foreign-Cu clearance and a physically clear0.30/0.10 mm B/In4
capture,including all existing physical holes at0.25 mm edge spacing.
Retain only the previously supported disjoint/adjacent outer-stack cases;
no new core or projected unsupported-hole exception. No PCB may be written.
A found access is partial,unselected and not an open-connection reduction.
Any subsequent complete route needs all0378 source,clearance,11-open,
qualification and separate selection gates. No rules,parts,current,logic,
protection,stack qualification or fabrication permissions change.
