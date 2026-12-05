2026-12-05 qualification update: S10 job `20261205T204840Z-4cfef35a`
PASS1211 controls, eleven actual-inventory rows checked at known occupied
locations, forced failure correctly rejected. Five input hashes/mode outputs
verified. Workload exit0; wall0.642624s, CPU0.0001782236h,
process peakRSS31040KiB, cgroup peak30064640B. Logs/accounting retained.
No free-region search, allocation authority or hardware action. Preparation
notes below retain the original tested scope.

# Partial memory interval overlay — preparation, 2026-12-05

S10 job `20261205T204840Z-4cfef35a` queued behind one existing job;
five explicit input hashes verified. No test/PASS claim yet.

The pure reporter takes one explicit candidate interval, declared cache/reader
granules and a bounded partial inventory. It validates every row before returning
any conflicts, checks unsigned64 extents/rounding/overflow, and reports payload
and rounded-footprint overlap separately. Entries with overlapping ranges and
distinct IDs retain their individual owner, evidence class and digest reference.
Unknown classes and duplicate IDs refuse; no provenance is silently flattened.

Known retained ELF, retained symbols/current source, retained CPU0 declarations,
current restore script and current DMA declarations remain separate. References
to the inventory hash bind the report that contains underlying source hashes;
they do not authenticate current use or upgrade source statements to binaries.

Even an empty explicit list returns NO_RECORDED_COLLISION_UNQUALIFIED, never
free/available/reserved. A complete=true assertion refuses because this reporter
cannot establish completeness. The function performs no path I/O, hardware
access, address selection, gap search, MMU/cache operation or firmware change.
Allocation/hardware flags always remain false.

Prepared tests use an independent interval arithmetic oracle for endpoints,
adjacent intervals and non-power-of-two footprints, malformed types/extents,
all evidence classes, duplicate/malformed rows and incomplete declarations.
The real partial report is hash-bound; probes target known occupied locations
only. A forced positive admission assertion must fail. Await actual S10 results.
