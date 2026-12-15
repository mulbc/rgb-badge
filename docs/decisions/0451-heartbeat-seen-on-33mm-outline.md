<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0451 Close HEARTBEAT_SEEN on the 33 mm outline

Date: 2026-12-14

Use the controller-side heartbeat route once the saved replay and inverse
checks pass. The longer local inner legs let the route join U49.3 and U50.6
without the extra ground return needed by the forward candidate. Keep the
outline, parts, eight-open copper, case targets and electrical requirements.

The route and its endpoint accesses add 148 conductors, including eight
outer microvias and two supported offset cores. The new tracks total
154.59 mm, including endpoint access. Three refills retain all 196 source
groups and 20,465 source conductors. The KiCad and physical counts both
reach seven, with no orphans and the exact 104 inherited DRC findings.
Gate A and physical enclosure fit remain pending.

The [saved checkpoint](../../hardware/coupon/rev-a/staging/led-seen-routing-trial-114x33mm.kicad_pcb)
has SHA-256 `10d9ed42b51431f3561c1f07e6cfeae918063c2fef2ba94bf7032a078b9696d0`.
Three inverse refills restore every earlier zone polygon and reproduce
the eight-open board bytes after restoring its original copper order.
The [replay plan](../../mechanical/review/seen-33mm-routing-plan.json)
is verified with `tools/check-clear-33mm-routing.py --seen` under
KiCad's Python.

For the next SCLK comparison, recheck the previously audited restored
column recipe and the exact U1.28 pad-centered B/In4 capture against the
seven-open board. Keep the prior three named column-related conductor
exceptions and apply no further source retirement. Require all seven-open
groups and remaining copper, including both display-control routes, to
survive before searching from the physical SCLK capture.

The original-resolution SCLK comparison retains every seven-open group
and exhausts 8,261 states. Compare 0.025 mm sampling from the same
capture, with an In2 preference and the same scoped recipe.

The fine forward search exhausts 32,262 states, again preserving seven
opens and every required group and conductor on rollback. Compare the
fine search in reverse, starting from the attached controller group and
keeping the physical driver capture as the destination.

The fine reverse search reaches its 750,000-state bound. It leaves
unexplored paths and returns to the seven-open input with the earlier
routes intact.

Rebasing the scoped row alternate from ADR 0446 produces an SCLK path
in 124,811 states with the lower-edge USB and battery window reserved.
It disconnects 33 VLED pads and uses 32 SCLK vias including the initial
capture. The trial is rejected. Compare the same input with a surface
preference, up to 2 mm of consecutive inner-layer travel and at most
ten further outer microvias and six offset cores during search.

The bounded comparison exhausts 31,880 states. It preserves the
seven-open input and leaves the shared clock bridge unfinished.

Two distinct mapped SCLK captures at (83.125, 8.950) and (83.000, 8.800)
mm also preserve every source group on the restored-column input.
Their forward searches each exhaust the same 8,261-state corridor.
