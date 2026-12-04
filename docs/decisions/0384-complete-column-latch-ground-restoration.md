<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0384: Restore the exact old ground group around a coupled RAM route

Date: 2026-12-04
Status: Accepted for bounded ignored RAM-only completion; unselected.

The0383 reverse column path and forward latch path each sever the old
PAIR03.1 ground connection after refill. Both are rejected as complete
candidates. No native open count or newly joined signal excuses that loss.
The local finer column screen finds a copper/drill-clear ordinary access
to In3 at84.280,7.750 mm,via two In4 tracks from the retained source capture;
that access is still partial. No narrow rule is adopted.

Permit a coupled RAM trial to retain only the specifically identified
temporary PAIR03.1 ground split while completing COL_05_B and LED_LAT,
then restore that same old ground group with added ordinary0.20 mm GND Cu.
No other prior-pad-group split may be tolerated even provisionally. This
is an intermediate-search allowance,not an acceptance or rule waiver.
No PCB may be written with an original ground split or incomplete column.

Ground repair is bounded x75–79/y5–9 mm,0.025 mm eight-neighbour steps,
200000 states per direction,10 mm conductor and at most four supported
outer0.30/0.10 mm microvias on B/In4/In3 (or F/In1 for an actual front pad).
Keep the unchanged0.20 mm foreign-Cu and0.25 mm physical hole clearances;
no ground Cu retires,moves,changes net or becomes orphaned. Plane targets
must be actual individual filled polygons carrying an original connected
main-ground Cu witness,not arbitrary anchors or net labels. Ground noise/
return-current capacity remains unqualified despite restored continuity.

Combined ceiling220 mm,twenty supported outer microvias/eight offset
mechanical cores; all signal-specific0383 limits still apply. The only
original retirement remains the exact named COL_05_B segment. Require
all200 old pad groups,all19652 other original attached Cu,all197 main
GND pads,VLED42/USB33/APP47,complete column/LAT and separate CC1/CC2,
11 matching native/physical opens and zero orphans. Freeze the complete
plan before PCB; all exact104,replay/inverse/fault/source/visual and separate
selection gates remain. Current/logic/protection,parts/profiles and every
electrical/process/fit/thermal/controlled-stack/541 historical centre-via/
Gate A hold stay unchanged. No fabrication or hardware claim is authorized.
