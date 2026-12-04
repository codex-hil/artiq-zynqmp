# Offline manifest preflight qualification — 2026-12-04

S10 job `20261204T214625Z-7286eec0` PASS3423 controls and forced-failure
negative. Four input hashes/mode outputs verified; workload exit0,
wall1.431303s, CPU0.0003974653h, process peakRSS31040KiB,
cgroup peak29503488B. Actual accounting and logs retained.

This completes only the first layer of the manifest contract. The pure function
checks exact schema/keys, strict unsigned64 types (rejects Boolean integers),
ABI344B/8 alignment, exclusive intervals, nonempty evidence bytes/hash binding,
allocation containment and cache/reader granule rounding. It accepts non-power-
of-two granules using division, checks rounding overflow, detects footprints
sharing excluded memory and binds the declared mapping span. Inputs remain
unchanged. Negative cases include all256 digest-bit flips for each of six blob
references, stale blob contents, missing/extra fields, endpoint adjacency,
malformed integers, reset/live claims and fabricated affirmative flags.

Synthetic opaque blobs are deliberately NOT real ELF/map/linker/ownership/MMU
evidence. Even these internally consistent inputs return PREFLIGHT_ONLY; all
static-reservation/cache/hardware/recovery flags remain false. Evidence hashes
bind bytes only. No path, command, debug transaction or platform operation is
executed. ELF symbols/sections/program headers, ownership inventory completeness,
actual mapping/granule semantics and live visibility remain unverified. Empty
exclusion lists are declarations, not proof of completeness. The null template
refuses. No address or memory reservation is selected.

Next implement a bounded read-only ELF64/AArch64 layout layer using synthetic
ELF fixtures and the retained image as a missing-slot negative. Verify exact
symbol/section bounds, writable load coverage, overlaps and malformed input;
keep mapping/ownership/live checks separately unqualified. Do not silently
promote preflight to the full STATIC_RESERVATION_VALID contract result.
