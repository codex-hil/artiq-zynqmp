# Kasli port role review — 2026-12-10

Owner confirms top connector Ethernet; second-from-top in the dual cage has
DAC directly to Genesys ZU. No cable move is requested. Preserve those cables.

MiSoC MiniSoC Ethernet requests logical sfp0. ARTIQ master DRTIO pads start
at sfp1. SatelliteBase, however, appends sfp0..2 (plus sfp3 on v2), and the
first channel becomes DRTIOSatellite. With SATA disabled the default upstream
is sfp0. The earlier candidate explicitly assumes sfp0; it is NOT admitted
for the reported wiring. A JSON description change alone cannot remap pads.

DAC is likely logical sfp1 based on the reported position and historical
Ethernet0/WAN1 arrangement. That is an inference; no fresh silkscreen/connector
mapping or board revision is claimed. Candidate hw_rev v2.1 remains unverified.
The secure-link project's v1.1 documentation does not establish current board
revision; the exact hardware must be bound before compilation/programming.

Next offline: explicit upstream-port/excluded-port design for a satellite
candidate using the existing DAC, with Ethernet-connected sfp0 excluded from
DRTIO. Do not simply swap sfp0 and sfp1 and accidentally turn sfp0 into a
DRTIO repeater facing the switch. Update channel/CSR/LED/reference-clock and
repeater mappings consistently, and verify default behavior remains unchanged.
Excluding sfp0 from DRTIO does not implement/preserve an Ethernet MAC in a
stock satellite image. Any Ethernet service requirement is a separate gate.
No code/configuration of the installed boards changed during this review.
