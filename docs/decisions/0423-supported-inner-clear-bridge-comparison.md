<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0423: Compare the supported inner clear bridge

Date: 2026-12-08
Status: Accepted for bounded ignored RAM only; unselected.

The F/In1-only searches exhaust880566 and630668 states, preserving only the
32-item partial input at9 opens. Compare an In2-only bridge and a supported
F/In1/In2 bridge from the same source-preserving endpoint recipe. Permit at
most two new F/In1 and two new In1/In2 signal accesses,all0.30/0.10 mm;
no new signal core,through or centre microvia. Keep0.20 width/clearance,
actual supported spans/0.25 hole-edge and full designed captures. Bound new
In1 signal to30 mm,In2 to120 mm,total signal180 mm. Compare forward/reverse
closed-set weight12/24,0.050 grid,2000000 states per source. No original
Cu/part/pose/profile or current/protection/default-off change.

The target metadata is canonical U49.2 on DISPLAY_CLEAR_OK; the actual search
uses real same-net original groups. The prior incorrect U51.2 metadata label
was corrected before any successor PCB; all physical recipes are unchanged.
Every197 original group/all20245 attached Cu and source faces/parts/profiles
must survive,including all power groups. Require complete8 matching opens,
zero orphans,exact104,finite/plane contacts,replay/inverse/fault/source/visual
and separate selection. All541 historical/qualification/Gate A holds remain;
no fabrication or hardware-operation claim.
