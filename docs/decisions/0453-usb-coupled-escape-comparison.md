<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0453 Compare the coupled USB resistor escape

Date: 2026-12-15

A wider comparison of R45 offsets and orientations on the seven-open
board finds 4,056 poses. Only the original pose clears foreign copper
and preserves the existing pad contact. An In3/In4/B search between
the original obstruction's two endpoints exhausts 12,515 states.
Extending the endpoints to the existing USB_DN_MCU vias at
(42.25, 9.75) and (47.35, 8.90) mm finds an 8.01 mm alternate with
two microvias. As an additive path it splits one APP pad and leaves
orphan copper after refill.

Compare this alternate in memory with only the contiguous original
In4 track interval between those vias omitted. Retain both original
vias, the B-side resistor contact, all other source copper and every
existing pad group. Check the combined R45.2 and R46.2 capture geometry
and native refills. An access result does not resolve the controlled
stack, coupled routing, reference plane or signal-integrity requirements.

Both captures pass the copper and hole checks on the replacement input.
All three refills show the same APP split at R80.1 and its five original
conductors, with eight matching opens and zero orphan copper. Compare
an additive return from that actual R80.1 group on B/In4. Keep every
original supply item and setting. Bound the repair to 15 mm and two
supported outer microvias, with all original pad groups and the scoped
USB replacement required after refill.

The additive R80 repair exhausts 2,373 states. Prefix refills preserve
R80.1 through the first 29 bypass items and lose it when the In4
segment from (48.050, 9.575) to (48.050, 9.325) mm is added. Compare
a wider via-to-via route that reserves this location in addition to
both resistor capture envelopes. Preservation of the full source
groups remains the acceptance check.

The R80 location reservation exhausts 57,001 forward and 1,501 reverse
states. Compare a final R80 return using In2–B, up to two additional
outer microvias and one established offset core within the same 15 mm
return budget. Preserve the isolated group's earlier conductors as
well as the complete supply group on the original board.

The inner R80 return exhausts 3,696 states. Narrower cut-location
reservations in the USB bypass comparison exhaust 57,031 and 57,021
states. No original conductor or power setting changes.

The finer 0.025 mm R80 return exhausts 14,850 states with 1,713 source
and 4,005 target samples. The eight-open USB trial still has the
original R80 branch disconnected. The selected board reproduces seven
opens, all 104 inherited DRC findings, and an exact inverse.

Terminating directly at the existing R45.1 pad contact also exhausts
the guarded forward and reverse searches. Screen a short relocation
around the original R45 pose, conditional on replacing only its
existing rear pad-1 tail. Keep the MCU-side via, the In4 conductor,
the footprint, both pad nets and the partner resistor fixed. Require
clear lands, courtyards, a real pad-1 connection to the retained via,
and a fully clear pad-2 capture. This is a geometry inventory. No
original copper is removed for the comparison.

The conditional screen evaluates 6,936 poses. It finds no pose that
retains the pad-1 lead, clears the surrounding copper and provides a
usable pad-2 capture with the existing In4 trace in place.

The earlier bypass search retains only one route history at each
grid point. Compare a search that keeps separate histories for each
via count at the same point. This can recover a candidate path if
the cheaper arrival used more vias. Keep the existing plane cut and
both resistor captures reserved. Require the same full refill checks.

The via-count comparison exhausts 249,475 states without finding
an alternate. The selected USB and power copper remains intact.
