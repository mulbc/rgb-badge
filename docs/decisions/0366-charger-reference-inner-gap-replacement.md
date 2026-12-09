<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0366: Replace only the proposed charger segment cutting application power

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

The frozen112-item rejected charger plan passes native source/new Cu and
holes,joins all three reference pads,but splits original APP47 into41+6.
Every19161 original Cu remains attached. Its full ledger is
mechanical/review/charger-reference-inner-discovery-plan.json, SHA
fcb6018b2854549b46f07d010eaa8ae976d576cd30b3853f6c5a6be006190aa3.
No PCB is written or selected.

Independent omission of each complete proposed In4 run shows only the
13-track run95.125,14.125–100.075,16.600 causes this split. Omitting that
run restores APP47/all202 original groups, with the charger join unfinished.
The other two omissions leave APP41 and are not adopted.

In RAM omit only those13 proposed tracks and their two proposed In3/In4
microvias at95.125,14.125 and100.075,16.425. Retain all other97 proposed Cu
and every original conductor/part/pose/rule. Search an ordinary0.20 mm In3
replacement between the actual retained proposed In3 endpoints at those
coordinates, x94–101/y13–18,0.025 mm eight-neighbour steps,60000 states,
20 mm replacement conductor and120 mm complete route. No new hole.

Screen every source/new foreign Cu and own foreign pad,merged tracks and
all retained proposed holes. Require all202 old groups/all19161 attached
original Cu,APP47/GND197/VLED42/USB33/gauge2/full reference3,13 matching
opens and zero orphans. A separately frozen complete plan and all native104,
replay,inverse,fault,source,visual gates precede PCB qualification/selection.
All prior analog/electrical/return/process/stack/fit/Gate A holds remain.
