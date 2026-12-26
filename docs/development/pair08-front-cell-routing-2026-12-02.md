<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete PAIR08 front cell —16 opens

Selected CAD source: `led-pair08-front-cell-routing-trial-114mm`, SHA-256
`4110fe9ea0e9cb35def1ebdff1c0707c67b9c020be7881ea8c26762b34edd8aa`.
The [frozen endpoint plan](../../mechanical/review/pair08-front-endpoint-routing-plan.json)
and [checkpoint](../../mechanical/review/pair08-front-cell-routing-checkpoint.json)
record the exact change and evidence. These are native CAD calculations and
checks for unbuilt coupon Rev A; no hardware is built or measured.

Move only PAIR08 to F86.8,16.6/270 degrees, exact1k Panasonic ERJ2RKF1001X
R13 to F86.5,18.6/0 and exact100k ERJ2RKF1003X R29 to F87.1,14.4/0.
Preserve every numbered pin, package/field identity and other480 poses.
Independent integer pin transforms and exact expected nonconductor
comparisons guard the native flips. The existing trial MOSFET package and
all other part/process acceptance holds remain unchanged.

The original R9/R13 bottom-placement studies retain all source Cu. All2178
R9 corner poses fail (924 courtyard/1254 pad-Cu). R13's clear B placement
cannot find a supported target gate capture: actual pad screens and bounded
2/4 mm fan-outs exhaust without a legal exit. These bounded failures do not
prove global impossibility. The independent front PAIR08 cell clears its
actual courtyards and pads and joins the previously open ROW_GATE_07.

Two complete candidates were rejected despite16 matching opens and intact
source groups. The nine-retirement candidate adds two dangling warnings,
for106 total findings. An original-source selector contact graph identifies
122 private selector Cu while preserving U2.4 and In1 backbone conductor
c020cb11-230a-5161-8ced-a46d3af59d84. The126-retirement candidate removes
those old private branches, but its new entry into the middle of the source
anchor leaves that conductor's original left endpoint dangling (105 total).
Both exact rejected plans remain frozen. The final route reaches the actual
original endpoint81.85,11.25, preserving the entire retained anchor.

Retire exactly126 fully catalogued private Cu, including four obsolete
unsupported centre microvias. No GND or VLED Cu is retired; retain R13's
original two-item source supply bridge. Preserve all19104 retained attached
source Cu and205 prior pad groups. Add51 Cu:47 ordinary0.20 mm tracks and
four supported0.30/0.10 upper microvias, with20.128784363880357 mm total
conductor. No new centre or mechanical hole. The ROW path reaches a retained
source through-hole; selector reaches the actual retained In1 endpoint.
VLED enters original/current In1 polygon2 in zone566adf1a-30fb-5b01-a217-
ee87a01be9a9, with original retained Cu witness
abc1bfc8-0dc5-5a66-9b6b-b25d215f4a70 touching the same actual polygon.

Native and independent physical counts agree at16:204 groups/188 nets,
GND197/VLED42/USB32, ROW18/selector3/gate4, zero orphan Cu. All483 parts,
source profiles,268 front courtyards and every changed conductor/moved pad
pass. All original/new and mutual new drill pairs pass the unchanged0.25 mm
policy, with one supported aligned outer stack and no other close pair.

Four prototype fills and two independent three-fill replays are byte-identical.
Exact inherited104 finding payloads pass, with only the independently checked
PAIR08 own-pad transform and preceding approved transforms. Three inverse
fills restore exact17-open parent bytes, all205 source groups and nine empty
integer zone XORs.48 fault rejections, eight hole controls and two courtyard
controls pass, including nine actual native pad/lead/plane disconnections.
A final row-tail deletion still touches the source capture; deleting its sole
outgoing lead verifies the real disconnection. The new ground route makes
an old source capture redundant; deleting the actual new ground-inner
capture verifies the real ground split. No failed assertion is waived.
All51 portable source commands and direct canonical/native/pin checks pass.
All12 native before/after wide/detail layer panels are reviewed;72 raw
visual artifacts and native evidence remain ignored under
`hardware/coupon/rev-a/build/pair08-front-cell-routing/`. Bounded discovery
and rejected-candidate logs remain under `build/row-gate-followup/`.

Run `./tools/check-pair08-front-cell-routing.sh` to replay the public gates.
The hosted workflow includes the complete new triplet and all frozen plans.
Prior selected17 source commit2f9b683 passed hosted checks
[46919684802](https://github.com/mulbc/rgb-badge/actions/runs/46919684802) and
[46919661818](https://github.com/mulbc/rgb-badge/actions/runs/46919661818).

Zero opens remain unfinished. R9's row-gate pull-up and remaining control,
power and USB signals still need closure.542 historical unsupported centre
microvias and all electrical/default-off/current-sharing/timing/thermal/
part/controlled-stack/via-in-pad/process/fit qualification and independent
Gate A holds remain unresolved. Fabrication remains prohibited.

Selected16 source commit56f6120 passes hosted validation [46928982782](https://github.com/mulbc/rgb-badge/actions/runs/46928982782).
