<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR 0394: Restore native producer order for the exact inverse proof

Date: 2026-12-07
Status: Accepted for validation only; no electrical or geometry change.

Removing the192 additions restores all original Cu declarations and200
pad groups,12 opens,but a refill in file-sorted Cu order produces a stable
four-vertex VLED XOR sliver of20029.5 nm² (2.00295e-8 mm²). That is not an
empty integer XOR and is not waived. Even seeding identical parent bytes
then refilling in sorted order reproduces the difference. Independent
replay through the original parent generator still reproduces exact
6332098d25a231f6e82782a1b5b03375293883606d88a04fc815ebbd7dcadc77.

The observed cause is native Cu declaration order. The source producer
loads its preceding source then adds385 Cu; the saved canonical file sorts
the resulting19653 declarations. KiCad10.0.6's loader preserves file order,
while API additions give a different native order. Reordering only the
inverse's existing raw Cu blocks to the original producer's native order
restores nine empty exact integer XORs and exact parent bytes through all
three native refills. No coordinates,UUIDs,types,parts,profiles,zone outlines
or source Cu are changed or retired; this is a serialization-order proof.

The public inverse must first prove its complete original raw Cu map and
nonconductor declarations equal the frozen parent. Obtain only an ID
permutation from the parent's frozen producer recipe; preserve every raw
inverse Cu block byte-for-byte while applying it. Recheck exact Cu-map/
nonconductor equality,load and verify that native order,then require three
fresh refills with12 opens/all200 groups/nine empty integer XORs and exact
parent SHA. No filled-cache copying,nonzero-XOR tolerance or source-data
replacement substitutes for these checks. Record the permutation hash and
raw producer-order reconstruction explicitly. All selection/Gate A holds
remain; this authorizes no fabrication or hardware claim.
