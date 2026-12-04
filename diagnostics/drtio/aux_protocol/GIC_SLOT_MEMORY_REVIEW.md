# Retained diagnostic-slot memory review — 2026-12-04

Decision: no address selected/reserved; DAP visibility NOT QUALIFIED.
Seven retained file hashes and exact ELF table walks are in
`master-gic-slot-memory-review/report.json`. No build or hardware access occurred.

The dated ELF places BSS at0x200000, size0x800d40; heap at0xa00d40,
size0xa000; aggregate stack section at0xa0ad40, size0xb000. Its EL3 stack
symbol is0xa14d40. These are occupied section bounds, not suggested slot
addresses or available RAM capacity. The linker declares OCM at0xfffc0000,
length0x40000, but that declaration is not a reservation or ownership proof.
No gpr/grd/gfc symbol exists in the retained symbol table.

The ELF's actual descriptors for BSS/heap/stack and OCM each use AttrIndx1.
Retained boot sets MAIR_EL3 to0xbb0400ff44: its source describes index1
as Normal inner/outer write-back/write-allocate/read-allocate. The same source
sets SCTLR_EL3.C and MMU enable. OCM's descriptor is in the2MiB block starting
0xffe00000; an OCM placement alone therefore does not avoid cache visibility
questions. This static walk is not a read of current TTBR/MAIR/SCTLR or proof
of current security/transaction attributes.

The platform's cache-disable calls belong to cleanup_platform, not init_platform.
Their presence is not evidence that data cache is disabled during capture.
A completed ordinary C store, READY flag or CPU-local readback does not provide
proof that this unqualified external debug path observes fresh backing memory.
No cache clean, invalidate, barrier, halt or MMU modification is authorized or
implemented by this review. A possible coherent debug path also needs evidence;
do not assume either coherency or noncoherency from a transport name.

BSS is NOLOAD in the linker, which does not establish reset retention. Retained
crt0 contains BSS clearing and conditional warm-boot skip paths. Actual executed
startup/reset/loading sequence and memory retention remain unknown. A slot in
BSS can neither be presumed preserved nor safely fresh after a restart. No
record may be recovered using a stale address across a new image or reset.

Next safe step: copy-only reservation/visibility admission manifest specification.
Require exact linked-image/section bounds, an explicitly owned slot, cacheline
isolation verified against the actual platform granule, and an independently
qualified post-fault reader/visibility path. Native8-byte ABI alignment is not
cacheline isolation. Do not select a spare-looking address or mark all OCM
uncached; neighboring allocations, mappings and CPU/PMU/FSBL use need review.
No live DAP read, new linker layout, cache operation or hook follows here.
