<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0338: Select the fully qualified PAIR08 front cell at16 opens

Date: 2026-12-02
Status: Accepted for CAD source continuation only.

Select the immutable endpoint-restored PAIR08 front-cell source, SHA-256
`4110fe9ea0e9cb35def1ebdff1c0707c67b9c020be7881ea8c26762b34edd8aa`, after all
ADR0337 qualification gates pass. All205 prior pad groups and19104 retained
source Cu stay attached:16 matching native/physical opens, GND197/VLED42/
USB32, row18/selector3/gate4, zero orphans. All483 identities,480 unchanged
poses, source profiles, independent integer pin transforms and actual268
front courtyards pass. No GND or VLED item is retired. Four obsolete private
centre microvias retire, leaving542 historical unsupported centre vias held.

Four stable prototype fills and two independent three-fill replays match.
Exact inherited104 finding payloads pass; three inverse fills restore exact
parent17 bytes, all205 groups and nine empty integer filled-zone XORs.
58 fault/hole/courtyard controls,51 source commands, the independently
recomputed original selector graph and all12 native layer panels pass.
The earlier106/105-finding plans remain rejected and frozen. Native fault
probes confirm nine actual pad/lead/plane disconnections. The final row-tail
segment remains overlapped by the source capture; the actual outgoing row
lead is the disconnection control. The new ground path makes one old source
capture redundant; the actual new ground-inner capture is the control.
No failing physical assertion or new DRC warning was waived.

Stage the reviewed PCB and byte-exact source profiles; direct canonical
portable/native verification precedes commit. Update the public selection
and checkpoint, then continue the zero-open goal with R9 and remaining
signals. No hardware is built or measured. All electrical/default-off/current/
timing/thermal/part/stack/process/fit and independent Gate A holds remain;
source selection is not fabrication approval.
