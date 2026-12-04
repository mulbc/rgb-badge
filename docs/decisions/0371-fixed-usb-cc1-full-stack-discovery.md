<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0371: Fixed USB CC1 full supported-stack discovery

Date: 2026-12-03
Status: Accepted for bounded additive RAM geometry discovery only.

Both0369 lower directions and the0370 forward B/F search reach600000
states without a join. Keep the source unchanged at13 matching opens.
Neither bounded result proves the net generally unroutable.

Probe a separate USB_CC1 route across B/In4/In3/In2/In1/F in actual physical
order. Use only ordinary0.20 mm tracks,supported adjacent0.30/0.10 mm outer
microvias and offset0.50/0.30 mm In2/In3 buried mechanical vias. At most12
new outer microvias and two new mechanical cores; no new through or centre
microvia. Same-net adjacent outer alignment is allowed only under the
existing exact support rule; mixed-drill or unsupported historical alignment
is never permitted. Screen every source/new hole and actual active-layer Cu.

Keep x25–109/y0.7–31.8 mm,0.025 mm eight-neighbour graph,100 mm actual
target radius,weight6/scaled empty-grid heuristic and140 mm total conductor.
Allow1200000 expanded states per direction because the narrower graphs
reached their bounds. Exact diagonal and full merged-Cu checks remain.

No PCB or original item/part/pose/pin/net/profile/rule/zone/current/protection/
default-off/firmware change. All201 old groups/all19268 original attached Cu,
APP47/GND197/VLED42/USB33/gauge2/reference3,separate full CC1/CC2 of three
pads,12 matching opens and zero orphans are mandatory. Retain exact rejected
RAM geometry and diagnostics for every failed source-group/Cu/hole gate;
no partial count is progress. Before PCB selection require a separate full
plan and exact104/replay/inverse/fault/source/visual qualification. All0369
manufacturer identities and Type-C/ESD/partial-power/return/process/fit/Gate A
holds remain unchanged; no fabrication or hardware-performance claim.
