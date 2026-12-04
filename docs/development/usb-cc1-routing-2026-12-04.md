<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Complete CC1 and supply-restoration continuation, 2026-12-04

The selected CAD study has12 matching native and independent physical open
connections,down from13. USB_CC1 joins U31.1,U33.4 and J1.A5 while CC2
remains a separate three-pad group. Every201 prior pad group and19268
original attached conductors survive. All483 exact parts,pads,nets,fields,
poses and source profiles remain unchanged. GND197/VLED42/USB33/APP47/
gauge2/reference3 and zero orphan conductors pass.

Manufacturer pin/package checks used exact ignored PDFs: TI TUSB320LAI
SLLSEQ8D,pin page3 and RWB0012A land/stencil pages36–37 (SHA
62f7b3f65338e25ebd6fd46ef04474ba806b06b1cc04bc0b3d7b8191b01ca87d);
TI TPD4E05U06 SLVSBO7O,pin page4 and exact DQA0010A land page29 (SHA
798ab5d3cf58d18abb1de446de304b402e794f10dbdba0d04bc40ea256002df8);
owner-supplied GCT USB4505-03-0-A A2 drawing,both sheets (SHA
b1ea604d8e579ee60bf3db78fc55a300bc107cb3bdb3ac3e6c881955898b52ad).
U31 CC1/CC2 remain pins1/2,U33 D2+/D2− pins4/5 and J1 A5/B5.
Connector0.80 mm target and finished thickness fit remain qualification holds.
PDFs and rendered manufacturer pages remain ignored and uncommitted.

Bounded lower-stack and full-through searches do not find a complete join.
The full supported six-layer search finds310 proposed Cu but cuts existing
VLED and USB filled necks. It splits supplies and orphans six original USB
conductors,so is rejected. Separate front/upper VLED and bottom/lower USB
repairs restore every original connection and attached conductor. Their
366-item complete RAM candidate has12 matching opens but its first PCB
has105 findings,including a new dangling In1 CC1 lead onto an interior
point of retained Cu. That prototype and its exact plan remain unselected.

Only its two proposed tail tracks are omitted. A bounded ordinary In1
search reaches the actual retained capture at106.700,17.500 mm,avoiding
retained USB_CONN_DM and preventing long overlap along the original CC1
track. The complete corrected plan retains364 proposed Cu and adds21 tail
segments:385 total additions,367 ordinary0.20 mm tracks,eleven supported
0.30/0.10 mm outer microvias and seven offset0.50/0.30 mm In2/In3 buried
mechanical vias. Total conductor124.06302955669602 mm,of which CC1 is
100.00629630260768 mm. No original Cu changes or retires. All source/new
copper clearances and physical drill checks pass under unchanged rules.

Twenty-five finite original contacts and four actual original/current
filled-polygon contacts are frozen. Each plane contact names an original
connected-Cu witness in the actual individual polygon; zone labels alone
are insufficient. The original padless USB branch is explicitly required
to remain attached. R9/R10 VLED and U39/R61 USB supplies remain joined.

The corrected prototype and two independent three-fill replays produce SHA
6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.
Native DRC retains the exact inherited104 finding payloads. The inverse
has three stable raw fills,13 matching opens,all201 original groups and
nine empty exact integer polygon XORs per refill. KiCad removes two
redundant collinear fill vertices from the USB In3 plane. Raw inverse SHA
fbe84b9a6eabc38e3ca0b4332ea8db669a16f023fa6516135cb0e5f0c49454f8
is therefore not the parent hash. After exact area proof,native setters
restore only the original polygon representation; saved bytes then equal
13-open parent88baa513344070a03a8d993b23ac318a14b6916b3f5b3f6002bf82be1e5788a7.
ADR0375 records this lossless reconciliation explicitly.

All51 controls pass:42 declaration/plan/DRC faults,eight shared hole
controls and one actual too-close same-span microvia fault. Ten actual
native connectivity controls cover CC1 terminals/leads/accesses,the VLED
and R61 repairs,and loss of the original padless USB branch. All57 portable
source commands,canonical pin checks and24 native before/after panels
pass. Native evidence and132 visual artifacts remain ignored under
build/usb-cc1-routing/; search and supply-repair evidence remains under
build/usb-cc1-13-discovery/. Public plans preserve both rejected versions.

Run `./tools/check-usb-cc1-routing.sh` for the public native gates. The
machine-readable checkpoint is mechanical/review/usb-cc1-routing-checkpoint.json.

Selected commit17ea1b61ae2e3d02574f17399a9f60b95e2bc44c passes
[hosted validation47377488111](https://github.com/mulbc/rgb-badge/actions/runs/47377488111),
verified against the exact selected head. The source-access fault now removes
the distinct upper In1/In2 capture at78.225,13.500 mm; it independently
disconnects CC1 and is rejected,complementing the lower outer-access fault.

Continue the12 remaining connections. This is CAD continuity only. The
541 historical unsupported centre microvias,controlled stack/process,
Type-C attach/ESD/partial-power,signal/return integrity,current and analog
capacity,thermal/fit and independent Gate A holds remain. No hardware
operation,USB compliance or fabrication release is established.
