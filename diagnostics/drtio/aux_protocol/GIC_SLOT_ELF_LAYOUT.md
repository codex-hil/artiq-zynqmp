# Bounded ELF slot layout qualification — 2026-12-04

S10 job `20261204T215148Z-ece6bb23` PASS5203 controls, forced-failure
negative and retained-image missing-slot negative. Five input hashes/output
modes verified; exit0, wall0.659261s, CPU0.000182945h,
process peakRSS33280KiB, cgroup peak32227328B. Logs/accounting retained.

The pure file parser bounds image64MiB, program headers64, sections4096,
symbols262144 per table and string tables8MiB. ELF64 little-endian v1,
AArch64 ET_EXEC only; extended indexes and unsupported layouts refuse.
It checks table/file/integer extents, NUL-terminated names, unique global object
symbol344B/aligned8, exact query address/section, writable allocated non-TLS
section, section containment, conflicts with other allocated sections/objects,
and one identity-addressed readable/writable non-executable PT_LOAD. File-backed
slot data must agree with the segment file mapping. NOBITS does not imply
initialization or retention. Conservative refusal may reject legitimate complex
ELF layouts; this is a narrow checker, not a general ELF loader/security parser.

Synthetic file-backed and NOBITS fixtures exercise all truncations, malformed
descriptors, deterministic byte mutations, hash mismatches, flags, symbol size/
address, overlapping sections and load coverage. The real dated retained ELF
is hash-bound and refuses exactly for absent slot symbol. Synthetic addresses
are fixture data only; no actual address is selected or memory reserved.

The highest result is ELF_LAYOUT_ONLY, with all reservation/hardware/recovery
flags false. Hashes bind bytes, not actual loaded image or trustworthy provenance.
Memory-plan exclusions, map/linker semantics, ownership, mapping attributes,
cache granules and live retrieval are outside this layer. No file write,
programming, debug or platform command occurs inside the parser.

Next compose manifest preflight and ELF checks with cross-layer identity,
address/size/section and footprint consistency controls. Preserve separate
ownership/MMU/cache/live refusals; do not emit STATIC_RESERVATION_VALID until
all independent requirements exist. Test stale or mismatched component results
using synthetic fixtures on S10, with no firmware or hardware changes.
