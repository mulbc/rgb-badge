<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# Source-preserving row-zero control alternative

The selected source remains nine opens. [ADR0442](../decisions/0442-additive-row-zero-control-bridge.md)
prepares an additive alternative for one row-control segment;it does not
select a board or change the row-off circuitry. The [frozen plan](../../mechanical/review/row-zero-access-plan.json)
has six ordinary0.20 mm tracks and one supported0.30/0.10 In1/In2 microvia,
2.993512 mm total conductor,between two real retained same-net vias.
All20245 original Cu and all197 original pad groups remain intact.

The [checkpoint](../../mechanical/review/row-zero-access-checkpoint.json)
records all483 fixed parts,three stable nine-open native/physical refills,
full captures/holes/old APP/GND faces,finite old-via contacts and independent
new-only continuity. Five single-item omissions disconnect the new-only
path;two short-corner omissions are masked by adjoining endcap overlap.
Both are recorded explicitly,with paired fault controls. This does not
claim that all seven single-item omissions disconnect.

The ignored prototype SHA345e5673c241797b080bc2c2ad85cfd3b4913950c1c2edf85b45d34bed197989
has exact104 inherited native findings. Two independent three-fill replays
reproduce those exact bytes. Removing only the seven additions reconstructs
the exact selected source in three inverse refills,with nine empty integer
zone XORs. Four native before/after panels were visually inspected. Run
`bash tools/check-row-zero-access.sh` for the public independent source,
part,contact,full-capture,hole,refill and new-only fault checks.

[ADR0443](../decisions/0443-coupled-row-control-column-access.md) separately
scopes the exact original ROW_SEL_00 horizontal replacement,alongside the
two previously qualified boot/column signal replacements. The32-item
coupled access input passes three ten-open RAM refills with only the
expected temporary column split. It preserves all20242 other original
Cu and old APP/GND faces;the original APP items remain untouched. Neither
this access input nor the standalone row bridge is a selected successor.

The current Nexperia pin table identifies U2.11 as Q0,an output;it is not
an address input. Its PDF byte download returns403 and the owner was asked
for a local copy. No retrieval workaround was attempted. The Diodes gate
MOSFET PDF matches the original audited SHA. Parts and numbered nets remain
unchanged. Native CAD checks do not establish row timing,noise immunity,
3.3V drive,current capacity or hardware operation. All manufacturer package,
electrical/process/fit/stack/541 historical centre-via and independent Gate A
holds remain;fabrication is prohibited.

The supported-layer column detour restores all 17 column pads and all
197 original pad groups. The trimmed 136-item recipe is frozen in
[the restored-column plan](../../mechanical/review/restored-column-routing-plan.json).
Run the portable plan check and the native reconstruction with
`tools/check-restored-column-routing-plan.py` and
`tools/check-restored-column-routing.py` respectively. The native check
confirms three nine-open refills, all 20,242 retained source conductors,
full capture and hole clearance, and the original supply and ground faces.
The latch join remains open.
