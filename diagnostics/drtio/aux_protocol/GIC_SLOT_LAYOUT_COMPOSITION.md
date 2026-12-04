# Combined file-layout qualification — 2026-12-04

S10 job `20261204T215639Z-97fedef0` PASS3179 composition controls,
forced-failure negative and5203 existing parser regression controls. Ten input
hashes and mode/regression outputs verified. Workload exit0; wall1.296437s,
CPU0.0003600378h, process peakRSS33476KiB, cgroup peak32247808B.
Actual logs and queue accounting retained.

The pure evaluator recomputes preflight and ELF checks for the same supplied
immutable image bytes, then compares actual section type/flags, slot extent,
whole-section allocation containment and cache/visibility footprint against
actual ELF neighbor sections and objects. It takes no cached PASS argument.
The parser exports actual type/flags/neighbors; its original suite was rerun
because this result interface changed. Separate synthetic fixture helper is
extracted from the previously tested generator without changing that test.

Controls include stale image hashes, changed symbols with fresh matching hashes,
wrong section/address/type, allocation cuts, both PROGBITS/NOBITS, independent
cache/visibility granules, all256 digest-bit flips per reference, forged claims,
and the retained missing-slot negative. A neighbor section OR object starting
exactly at slot end can still share its rounded footprint and must refuse;
a section exactly at footprint end passes this boundary check. Inputs stay
unchanged. No real address is selected or memory reserved.

The highest result is COMBINED_LAYOUT_ONLY. All ownership, cache-visibility,
static-reservation, hardware and recovery flags stay false. Exact map/linker
hashes still bind opaque bytes, not semantic agreement; non-ELF users and
completeness of dynamic exclusion inventories remain unverified. No actual
MMU, cache, loader, readout or concurrency proof is added by composition.

Next read-only work: inventory actual retained map/linker inputs and explicit
non-ELF/CPU/DMA/restore exclusions; identify missing ownership evidence without
inventing a free region. No linker change, hook, live access or recovery follows.
