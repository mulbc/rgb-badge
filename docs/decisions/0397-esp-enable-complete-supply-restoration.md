<!-- SPDX-License-Identifier: CERN-OHL-S-2.0 -->

# ADR0397: Restore supplies around the proposed reset-enable route

Date: 2026-12-07
Status: Accepted for bounded ignored RAM correction only; unselected.

ADR0396's reverse ESP_EN search finds a 193-item ordinary supported-layer
signal path, 79.531666628952 mm, but refill splits PAIR03.1 from ground and
26 pads from the original APP supply. Reject the incomplete path. Freeze
its exact proposed copper as esp-en-discovery-plan.json, retaining every
original conductor and part. No successor PCB is selected or written.

Inventory the actual individual filled polygons, original witnesses and
retained copper in the split groups. Compare ordinary0.20 mm local bridges,
with supported0.30/0.10 outer accesses, on0.10 mm plane-capture samples and
0.025/0.05 mm exact ordinary trace graphs. At most30 mm additional conductor,
24 outer accesses and four offset0.50/0.30 In2/In3 cores total. No through
or unsupported centre hole. Keep full designed annuli, ordinary spacing,
physical hole/edge floors and exact original source geometry. Alternatively
lift only proposed ESP_EN sections to restore actual original plane necks.
No original Cu retirement or part migration is authorized.

Every original199 pad group/all19845 attached Cu and all483 parts must
survive, with complete APP47/GND197/VLED42/USB33 and no orphan Cu. Require
10 native/physical opens, actual original via-face contacts and exact104
before freezing a complete routing plan. A later separate selection still
requires replay/inverse/source/fault/visual gates. All current, protection,
default-off, analog/signal/USB/process/fit and independent Gate A holds stay;
no hardware-operation or fabrication release claim follows this study.
