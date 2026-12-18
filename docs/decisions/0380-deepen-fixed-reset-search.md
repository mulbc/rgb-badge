<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0380: Deepen the finite fixed-reset graph without changing its rules

Date: 2026-12-04
Status: Accepted for ignored RAM discovery only.

The three0377 reset attempts reached their600000-state limits with no
join. A larger search is justified before considering any placement or
width change. Extend only the full physical B/In4/In3/In2/In1/F graph to
2000000 expanded states in each direction,weighted heuristic6,all other
0377 coordinates,step size,length/hole ceilings and native source/new
clearances unchanged. Preserve raw unsuccessful evidence rather than
relabeling a finite limit as physical impossibility.

Every200 original group/all19653 original attached Cu,all483 parts/profiles,
reset/default-off/current/protection behavior and all qualification holds
remain fixed. Require11 matching opens/no orphans and every0377 later
qualification/selection gate. No PCB write,rule relaxation,hardware claim
or fabrication release follows from extending this computational bound.
