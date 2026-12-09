<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0398: Screen local thermistor poses within the reserved sensor area

Date: 2026-12-07
Status: Accepted for read-only RAM screening only; manufacturer review pending.

The fixed TH1.1 coarse access graph exhausts3,047 states; a0.005 mm local
ordinary-width graph exhausts82,637 queued points without a full supported
B/In4 capture. Earlier ADR0122 colour transfers also fail. These finite
misses do not establish impossibility. Compare a local footprint placement
screen before repeating longer searches from an inaccessible fixed pocket.

Screen only exact NCU15XH103F60RC TH1, retaining its original side, symbol/
pad/net geometry and fields, within1.5 mm of54.375,16.125 mm. Compare0.10 mm
translations and original/90-degree rotations. The entire courtyard must
remain inside the existing battery-facing sensor reservation x49.5–59.5,
y12.25–20.25 mm. Every other footprint and every original conductor stays
fixed. No original ground leaf may retire; require an ordinary0.20 mm clear
new lead of at most2 mm from moved TH1.2 to its actual old attached ground
endpoint, with real contact at both ends. Screen full0.30/0.10 supported
B/In4 capture circles, actual foreign Cu/holes, unchanged0.20 spacing and
courtyards. If the pad-centre capture fails, screen0.10 mm capture offsets
within0.60 mm, joined by a clear ordinary TS lead; require its spacing to
the proposed ground restoration too. No new core/through via, clearance relaxation or PCB output.

A clear sample is only a geometry proposal. Recheck the exact manufacturer
package/lands before migration or adoption; the official product page is
inaccessible and an owner copy has been requested. Later full routing needs
an exact pose/contact ledger, complete199-source-group/all19845-source-Cu
restoration, fewer matching native/physical opens, exact104 and separate
replay/inverse/source/fault/visual/selection gates. Remain within the original
sensor reservation and retain all ADR0019/0024 cell-proxy thermal, insulation,
swelling, analog current/threshold and independent Gate A holds. No hardware
or thermal qualification, current-setting change or fabrication is authorized.
