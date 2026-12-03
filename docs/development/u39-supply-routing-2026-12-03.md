<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Fixed U39 supply continuation, 2026-12-03

The selected CAD source has14 matching native/independent physical open
connections. It joins exact TMP390A2DRLR U39.5 to the original main USB
logic supply, preserving every203 prior pad group and all19124 original
attached conductors. All483 parts, footprints, pads, nets, fields and poses
remain exact. Main GND197/VLED42/USB33 and zero orphan conductors pass.

The manufacturer pin table and DRL0006A package/land drawings were visually
rechecked from cached TI TMP390 SBOS904A PDF SHA
49bba45b91c8e4671d75692696c183eebd4f075ee674be362d84286b41389a95.
Pin5 is VDD; six0.67×0.30 mm lands retain0.5 mm pitch and1.48 mm row
separation. C50 remains U39's existing capacitor at the original3.816022 mm
pad distance; C51 remains U40's capacitor. Close bypass/programming and
thermal qualification remain unresolved. Vendor PDFs/renders stay ignored.

The retired PAIR09 selector wall opens a new B corridor on the15-open
source. Direct B, B/In4, aligned B/In4/In3 plane entries, In3 plane
approaches and four-outer-via B return studies all fail bounded searches.
They are not adopted. The frozen full plan retains their ignored raw
evidence paths and hashes. ADRs0354–0359 record bounds and rejection results.

The successful additive route uses34 ordinary0.20 mm tracks,two0.30/0.10 mm
outer microvias at57.950,17.700 and an offset0.50/0.30 mm buried In2/In3
mechanical via at59.550,17.900. Total conductor9.490257227199532 mm.
Actual retained main-supply conductor86d411d2-90b1-5b32-9e91-a64bf89c470f
is contacted on In2. No original Cu retires, no part moves and no new centre
microvia or drill exception is introduced. The new core's one close projected
F/In1 source hole has supported disjoint spans; the lower pair forms one
supported aligned adjacent outer stack. No other close drill pair is waived.

The complete plan froze under ADR0360 before the ignored prototype was
written. Three prototype fills and two independent three-fill replays yield
SHA d1fcc722695419f282b3edeebf4d6071d59c11e99a9920b2c1b399d013893709.
Exact inherited104 native finding payloads pass under the unchanged prior
part transforms. Removing only the37 additions restores exact15-open parent
SHA fc72f7fa113a17587079bb4246e469127f5deba2f77c2e63c0662c7f3e4a2694
across three inverse fills, all203 original groups and nine empty integer
filled-zone XORs.

All47 fault/drill controls pass:38 declaration/plan/DRC fault rejections,
eight shared hole controls and one actual too-close mechanical-core fault.
Six faults independently disconnect actual native pad groups, covering
the source pad, B lead, both outer accesses, core and In2 lead. Pad and via
removals target actual critical contacts; deleting a short lead still covered
by a pad's copper is not misreported as a native disconnection.

All54 portable source commands, canonical circuit and pin checks pass.
All six native copper layers were viewed in before/after wide and detail
panels, with37 additions highlighted.72 raw visual artifacts and native
logs/replays/faults remain ignored under build/u39-supply-routing/.
Run `./tools/check-u39-supply-routing.sh` for public native replay gates.
Selected parent commit744715db863dc7b78ff279ebcdf8125f8ac1b367 passes
[hosted validation47159347740](https://github.com/mulbc/rgb-badge/actions/runs/47159347740).

Selected14-open commit9da75ad2bf132f3856fb32b613d4c3047c5fb8b9 also passes
[hosted validation47164727632](https://github.com/mulbc/rgb-badge/actions/runs/47164727632),
verified against its exact commit SHA.

Continue the14 remaining control, power and USB connections. Zero opens,
541 historical unsupported centre microvias and all electrical/default-off,
current-sharing,timing,thermal,bypass/return,part,controlled-stack,via-in-pad,
process,fit and independent Gate A qualification remain unfinished.
No board has been built or measured. Fabrication remains prohibited.
