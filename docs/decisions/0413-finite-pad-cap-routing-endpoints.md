<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0413: Compare finite pad-cap contacts in fixed-source routing

Date: 2026-12-07
Status: Accepted for bounded ignored RAM geometry only; unselected.

The U48.2 local centre-seeded graph has no outgoing clear step because its
ordinary cap approaches adjacent unconnected land88a4f051-d3a8-5672-b0f3-d0f806d0c2b5.
This proves only a blocked centre pocket. The coarse tool already starts on
pad boundaries but does not sample the exterior cap-overlap contacts that
its existing track-endpoint code supports. Compare four additional axial
points per actual rectangular/rounded pad, offset outward by half the new
0.20 track width minus0.005 mm. Retain a point only if its real native
full-width cap intersects the actual pad's effective shape. No fake land,
remote same-net zone, moved part, narrowed wire or clearance exception.

All point/lead/edge/via/physical-hole rules and ADR0412 bounds remain.
After refill, require the native and independent groups to join at the
actual original pad, preserve all198 groups/all20072 attached source Cu,
and pass every9-open/native104/contact/replay/inverse/fault/source/visual
and separate-selection gate. A sampled contact alone is no progress.
Qualification and Gate A holds remain; no fabrication release.
