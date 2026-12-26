<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0409: Close the prepared reset branch with ordinary bottom copper

Date: 2026-12-07
Status: Accepted for ignored RAM search only; unselected.

Local transfers from the proposed middle reach bounds or exhaust. Compare a
simpler ordinary bottom continuation from the original ESP_EN branch to the
prepared right-hand proposed route. Omit only the29 proposed R80 access items,
rejected proposal rows169–192 as present,and the two later proposed In3 access
items at44.700,9.750. Also omit the five proposed R43/APP-stub repair items
made unnecessary by removing that left signal tail. Every original source
Cu/part remains fixed;the selected board remains unchanged.

Require the resulting partial input to preserve all199 original pad groups,
all19845 attached Cu and complete original supplies before searching. Search
only B.Cu with ordinary0.20 width/spacing,0.025/0.050 samples,weight24,at most
2000000 states per direction over the actual board field. No new hole or
fabrication-process assumption. Count the new wire as ESP signal within the
existing180 mm signal bound;retain the30 mm repair bound.

Preserve every partial-input pad group and attached conductor after a join.
A successor still needs10 native/physical opens,zero orphans,actual original
faces,all483 fixed parts/profiles,exact104,frozen contacts/replay/inverse/
fault/source/visual and separate selection. No source retirement,current,
protection,default-off or qualification/Gate A changes;no fabrication release
or hardware-operation claim.

The initial forward search reaches its2,000,000-state bound. For this static
single-layer,no-new-hole graph,compare a closed-set traversal that expands
each grid point once,forward and reverse,under the same bound and physical
checks. Record the changed search tool hash;no optimality claim or selection
waiver follows from traversal order. Preserve the earlier bounded result.
