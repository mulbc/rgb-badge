<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0388: Lift only proposed VBUS runs out of original supply planes

Date: 2026-12-04
Status: Accepted for bounded ignored RAM-only correction; unselected.

The0387 coarse forward VBUS search finds177 proposed Cu,85.33428460391414 mm,
but splits original VLED8 pads and APP R106. It is rejected. Reverse also
finds a path but splits VLED,GND,USB and APP,so is rejected separately.
Neither is an11-open source-preserving candidate or a PCB. Archive their
exact ledgers before attempting corrections. Forward uses16 outer microvias
and ten offset mechanical cores,exceeding0386's initial eight-core ceiling;
that ceiling has not been silently met or waived.

Test only proposed-run layer lifts around the forward recipe. Omit its
nine In1 tracks between the actual proposed I1/I2 captures76.600,13.600
and81.800,18.600. Keep those captures; add supported F/I1 captures at the
same positions only if Cu/hole checks pass,and ordinary0.20 mm F routing
between them,x75–84/y12–20,0.025 mm/eight neighbours/150000 states/30 mm.
This tests removal of the long signal cut through the VLED plane.

Omit only the proposed final In4 run from86.850,22.650 to91.900,23.900
and its proposed91.900 In4/B capture. Keep the existing proposed In3/In4
start; add a supported In4/B capture there and ordinary B routing to the
actual retained proposed B-lead endpoint91.900,23.900. Bound x85–94/y21–27,
0.025 mm/eight neighbours/150000 states/30 mm. This tests removal of the
signal cut through the application plane. No original source Cu retires.

For this complete RAM correction only,raise the explicit inventory ceiling
to24 supported outer0.30/0.10 mm microvias/twelve offset0.50/0.30 mm
In2/In3 mechanical cores,total180 mm. Profiles,physical hole/edge/Cu
clearances and supported close-span rules stay unchanged; there is no new
centre microvia,through hole,narrow Cu or clearance/process qualification.
The additional count is recorded for later engineering review,not fabrication.

All other proposed Cu is held fixed; all200 original pad groups/all19653
original attached Cu,483 parts/profiles and current/protection settings
remain exact. A complete correction must restore VLED42/APP47/GND197/
USB33,separate complete CC1/CC2,VBUS8,11 matching opens and zero orphans.
Freeze a complete ledger/contact plan before any PCB. Exact104,replay/
inverse,fault/source/visual and separate selection gates plus all electrical/
thermal/process/fit/controlled-stack/541 historical centre-via/Gate A holds
remain. No uncorrected supply split or fabrication release is authorized.

The exact F capture at76.600,13.600 conflicts with retained COL_02_G
F copper and is rejected. Permit each proposed outer lift capture within
±1.0 mm of its specified actual source point,reached by ordinary0.20 mm
short Cu on its original inner layer. Use0.025 mm/eight neighbours/10000
states per capture and all unchanged Cu/hole checks. A nonaligned capture
must clear the existing source hole physically; no offset adjacent-hole
exception is allowed. Recheck every original filled-plane connection after
all short leads and outer paths; no local-access result is an acceptance.

The first copper-clear F capture lies in an enclosed F routing pocket;
the x75–84/y12–20 outer path exhausts3280 states. Compare the F path only
within x74–85/y9–25,up to300000 states/40 mm,retaining total180 mm. Use
an exact native F flood from the other lift endpoint to select a capture
in that same reachable component,then screen its actual via and short
inner lead. This rejects clear-but-unreachable captures without changing
any source,clearance,hole,complete-plane or qualification requirement.
