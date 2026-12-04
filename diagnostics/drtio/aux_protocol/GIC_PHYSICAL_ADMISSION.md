# GIC physical-observation readiness — 2026-12-04

Status: SOFTWARE MOCK QUALIFIED; LIVE OBSERVATION NOT READY.
This review performed local file/hash/free-space reads only. It did not open
JTAG/UART/Ethernet, acquire a board lease, reset or power-switch any device.
No device failure or current physical image is inferred from old evidence.

## Established now

- Separate RAM adapter + copied main passed S10 QEMU composition. This covers
  callback/clear-work limits, source-copy default-off equivalence and sentinel
  service ordering. It does not cover live GIC or physical service latency.
- The historical restore manifest's seven files are present and match their
  exact stored hashes: PL, CPU0, CPU1 worker/start bridge, FSBL, PMU, PS init.
  The retained CPU0 file SHA256 is
  `29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3`.
  This is a file identity, not proof it is loaded.
- Historical 2026-10-22 evidence reports successful single-board restoration
  and service checks. It is not a new restoration or proof of the current
  runtime. The present hash recheck is recorded separately from that history.
- Read-only current storage inspection passes existing thresholds on output,
  checkout, AMD home/tmp and hosttmp. No reserve was allocated, thresholds
  changed or unrelated data removed; recheck/reserve is needed for any future
  recovery window under the existing wrapper.
- The canonical Genesys lock file exists. Existence says nothing about current
  ownership/availability; this turn did not acquire it or test the device.

## Observation-only gates still open

| Gate | Current evidence | Concrete next action |
| --- | --- | --- |
| Current physical image/board/transport | Not observed this turn; old DHCP/JTAG addresses are hints | Establish a bounded identity/status path under the canonical lease before register reads; do not identify by IP alone |
| CPU0 bank and security transaction attributes | No qualified live binding; PSU/AP0/labels are insufficient | Specify a CPU0-executed single-view observer contract; unavailable second view stays explicitly unavailable |
| Current EL/DAIF and sampling interference | Only synthetic supplied contexts | Describe point-of-observation context and limits; foreground sampling cannot certify IRQ entry |
| Read failure/timeout and bus behavior | RAM callbacks only | Require an evidenced bounded access mechanism; count limits do not recover a stalled AXI/DAP transaction |
| Physical network/worker coexistence | RAM service sentinels only | Qualify actual service timing separately once a real observation path exists |

A Genesys-only observation does not require the Kasli cable or Kasli lease if
Kasli is untouched. All Genesys JTAG/UART/network accesses require the existing
absolute canonical lock; any action affecting additional hardware must also
hold its own verified lease. No real collector is provided by this review.

## Additional gates for loading a changed runtime

A diagnostic deployment is a distinct operation from observation. It would
need exact candidate/restore manifest binding, independent recovery context,
lease/storage rechecks and restoration validation. The existing bounded
`test_candidate_runtime_hw.py` owns the lease through validation/restoration;
`load_rtio_runtime.py` itself assumes parent ownership and resets/reloads the
board. Do not invoke that loader as if it were a passive snapshot tool.
Historical PMU/recovery exceptions and maintenance restrictions must be
reconciled before such a load. No load or recovery trial is scheduled here.

## Broader role-reversal gates remain separate

The plan still records direct Genesys-SFP+/Kasli04-SFP0 cabling as unconfirmed.
The 2026-11-17 review retains timing/CDC, two-board restoration, runtime and
physical-GT gates. Some old implementation entries predate the later mock
master-start work: they must not be read as a current all-or-nothing status.
Neither mock progress nor a single-board GIC snapshot qualifies the two-board
master/satellite system or clears clock/worker/IRQ/FPU recovery constraints.

## Next safe offline work

Define a CPU0-executed, single-security-view observer contract that reports the
other view as unavailable, with explicit context/identity/time declarations and
no security transitions, IRQ masking or transport claim. Bind it to existing
source/evidence; do not implement a live MMIO backend or deploy firmware yet.
