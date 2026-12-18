<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0405: Reserve the ground corridor during the whole proposed APP access search

Date: 2026-12-07
Status: Accepted for ignored RAM search only; unselected.

The R80 source In3 component has only a small set of clear0.50 mm core sites,
all of which strand the retained ground stem. Local core/lead variations do
not restore it. Compare a different full supported-layer access from R80
rather than accepting an access in that component.

Omit only the29 proposed R80 access items identified by difference between
the protected-ground recipe and first full R80 repair. Keep the completed
APP stub/R43 corrections,the explicit two-pad ground return,and every original
Cu/part/profile fixed. Require the partial input to retain all original
attached Cu and197 ground pads before searching. It remains unselected.

For new APP core candidates,reserve a1.50 mm radius around the proposed
GND core50.575,9.600 mm. For new APP In2 trace edges,reserve1.00 mm around
that core. These are conservative search exclusions,not physical-rule or
clearance exceptions. Compare forward/reverse supported six-layer graphs,
0.025/0.050 mm,weight24,at most2000000 states per direction,in x44–61,y6–17 mm.
Actual full annuli/0.20 foreign spacing,physical holes/0.25 edge clearance,
five-core/24-outer and30 mm repair bounds remain unchanged.

A path must preserve every partial-input pad group and attached conductor
before it is a candidate. Complete selection still requires all199 original
groups/all19845 attached source Cu,actual original via faces,zero orphans,
10 native/physical opens/exact104,replay/inverse/source/fault/visual gates.
No source retirement,part/current/protection/default-off or qualification
change;no hardware-operation or fabrication release claim is authorized.
