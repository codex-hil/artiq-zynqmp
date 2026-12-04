# Slot reservation and visibility evidence contract — 2026-12-04

Status: specification and unqualified template only; no verifier or reservation
implemented. `gic_slot_manifest_unqualified.json` deliberately leaves every
platform-dependent value null. Its 344-byte/8-byte slot ABI is qualified for the
current C type only, not a physical allocation or cache granule. A hash binds
bytes; it does not authenticate the evidence's source or establish its validity.

## Offline reservation checks

A future offline verifier may return STATIC_RESERVATION_VALID only after all
of these independent checks pass against the supplied ELF/map/linker inputs:

1. Exact image, map and linker hashes match the manifest; required uniquely named
   slot symbol and section exist in the exact ELF. Symbol size equals the bound
   ABI, and offsets agree. No address is imported from a previous build.
2. All ranges use unsigned64 values and exclusive ends, with no overflow or
   truncation. Slot interval is fully contained in one explicit allocation.
   Typed alignment is correct. Zero-size, missing, negative, Boolean-as-integer,
   inverted and wrapping ranges refuse. `slot_bytes` must match qualified ABI.
3. Allocation has an explicit exclusive owner in the reviewed memory plan.
   Section/program-header flags and type support intended writable RAM use.
   NOLOAD/NOBITS means no stored initialization bytes, not retention or freshness.
   A linker MEMORY declaration or an apparent gap alone is not ownership.
4. Check every declared excluded range and actual neighboring allocated ELF
   interval. Reject overlap with code, live data, heap, stack, tables, DMA,
   other CPU/PMU/FSBL uses, buffers and restore-loader destinations. Heap/stack
   dynamic extents and non-ELF users require separate evidence, not inference
   from the static section list. A missing exclusion inventory refuses.
5. Cacheline/reader visibility granules are positive platform-evidenced values,
   not defaults or copied from ABI alignment. Enclose the slot in the union of
   all relevant granule footprints; the entire footprint must be inside the
   exclusive allocation and disjoint from all neighbors/excluded ranges.
   Round begin down/end up with overflow checks; do not assume power-of-two
   granules unless that property itself is required and validated.
6. Bind the exact static translation-table walk and attribute interpretation
   for every covered mapping granule. A mapping crossing needs review on both
   sides. Review any proposed attribute change at its actual mapping granule,
   including neighboring allocations. Do not equate 344-byte reservation with
   permission to modify a2MiB descriptor, or assume OCM uncached.

Such success is a file/layout result only. It must leave live visibility,
post-fault retrieval, hardware and recovery claims false. Missing/unknown data
fails closed; no inferred addresses, default granules or auto-reservation.
The current retained ELF has no slot symbol and cannot satisfy these checks.

## Independent live prerequisites (not implemented)

Before a real post-fault reader could be admitted, independently establish:
actual board/transport under canonical leases; exact loaded image and CPU/
transaction security context; initialization and single-use ownership; actual
reader transaction and liveness after the nonreturning prior handler; and
publication ordering/cache visibility through that exact path. CPU-local
readback, READY, source comments, unrelated old tests and a CORR-like status
flag are insufficient. Evidence must cover a completed payload and metadata,
not just the status word. The serialized C adapter supplies no atomic protocol.

The manifest is not a hardware command and contains no credentials, lease
unlock token, debug write recipe or requested MMU/cache operation. Do not
perform cache clean/invalidate, halt, reset, reload or alternate transport
probing from manifest contents. An unknown reset/reload history refuses; a
known reset/reload since initialization invalidates the slot/session. If future
retention is needed, it requires a different explicitly qualified lifecycle;
it is not a Boolean override of this contract. No recovery claim follows even
from an independently successful diagnostic read.

## Future verifier outputs and negative controls

Return independent statuses: INVALID_INPUT, STATIC_REFUSED,
STATIC_RESERVATION_VALID, LIVE_UNQUALIFIED. Never emit HARDWARE_ADMITTED
or RECOVERY_ADMITTED from the offline verifier. Preserve input and old output
on invalid/preflight failure; check the current status before using results.
Unknown keys/versions, malformed types and fabricated true claim flags refuse.

Next implement a pure offline manifest/layout validator with synthetic fixtures
and negative controls for exact boundaries, overflow, cacheline sharing, mapping
crossings, missing exclusions/ownership, stale image and forged live claims.
Test it on S10 with real accounting. Fixtures must be labeled synthetic, with
no actual board address/reservation or deployment effect. The retained ELF is
a negative fixture (missing slot), never a reason to synthesize a reservation.
