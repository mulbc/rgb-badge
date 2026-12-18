<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0336: Restore the exact original selector junction

Date: 2026-12-02
Status: Accepted for RAM-only endpoint restoration.

The126-retirement prototype is stable and preserves16 opens/all205 groups,
but has105 native findings. Its new selector lead enters the middle of the
retained7.6 mm In1 anchor c020cb11-230a-5161-8ced-a46d3af59d84, leaving
that original conductor's left end dangling. Reject this candidate; keep
its frozen plan85a37c4f5f9e9e179cfca8fafdc98a728fac260a5485d005d7636ed21c8f6ced
and raw evidence. Do not trim, retire or mask the retained source anchor.

Keep all126 exact retirements,19104 retained Cu and original poses. Replace
only the new four-item selector access route with a bounded F/In1/In2/In3
RAM search to the actual original In1 junction81.85,11.25, rather than any
interior point of the anchor. Keep the existing fixed ten and row thirteen
new Cu. The ADR0332 bounds, source/new clearance and drill inventory limits
remain unchanged. A complete16-open/all205-group/no-orphan RAM candidate
needs a separate frozen full plan before any further PCB write. Every exact
104/replay/inverse/fault/source/visual and fabrication hold remains unchanged.
