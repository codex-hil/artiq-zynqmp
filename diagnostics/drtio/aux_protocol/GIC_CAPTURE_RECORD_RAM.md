# Default-disabled owned RAM capture record

`gic_capture_record_ram.c` copies a borrowed 176-byte area and seven raw 64-bit
context declarations into caller-owned storage. It retains no borrowed-area pointer as a live reference. Raw saved/context
words may contain numeric address values; they are owned diagnostic bytes,
not references used to read the old stack later. This is a RAM constructor, not the
production capture hook; it performs no stack/banked capture, decoding, ELR
write, recovery, handler installation or MMIO. It is disabled unless
`GCR_ENABLE_RAM_ONLY=1`.

## Ownership and unverified metadata

The 328-byte record owns 176 saved bytes, the 56-byte context, an unknown/zero
image digest and request identifier, format/source tags and explicit availability
and action flags. Context order matches the copy-only ABI: ELR, SPSR, ESR, FAR,
MPIDR, raw CurrentEL, handler DAIF. These are copied values, not authenticated
processor observations. Handler DAIF is not reinterpreted as interrupted DAIF.
FAR validity, CPU identity, image, security view and request remain unknown.
All hardware/runtime/physical/recovery/handler fields remain false, including
for a caller's synthetic-source declaration. There is no proposal target.

Source kinds are only synthetic or unverified **declarations**, not trusted
capture states. No constructor argument can set admission/identity flags. The
record's fixed schema/lengths identify its RAM format; they do not prove a live
BSP layout, image or atomic capture. No adapter silently marks an unverified
record synthetic or eligible for recovery.

The caller supplies stable accessible RAM, aligned output/context objects and
exact source/context lengths. Raw byte alignment may be arbitrary. Typed
pointer alignment, extent overflow, output/input overlap and source tag are
checked before writes. Refusal/disabled returns leave output unchanged; callers
must use the current return status, not cached content. Pointer arithmetic
checks do not prove backing RAM. Concurrent mutation/readers and real RAM faults
are outside this contract; publication is not atomic.

A successful call copies all owned data before returning. Later source changes,
freeing or loss of access cannot affect this stored record. It provides no
asynchronous borrowed pointer. The fixed copy/store count is not a foreground
poll budget, bus completion bound or actual handler timing qualification.

## Native S10 controls

ASan/UBSan tests cover both source declarations and 16 raw alignments, each bit
of all saved/context bytes, invalid sizes/tags/null/wrapped pointers, unaligned
output, overlap and unchanged inputs/refusals. Exact-size source/output buffers
end at protected pages. After a successful copy both original source/context
are overwritten and protected against access; the owned record is checked
independently. Default and explicit-zero builds must not access invalid inputs
and must have identical code. Module mutable storage is forbidden. Native
compiler stack-protector helpers, if present, must be explicitly identified and
verified; this is not a freestanding-runtime qualification.

S10 job `20261204T171150Z-bdb7d153` collected **2,527 native controls PASS**, plus default/zero no-access and text-equivalence checks. Four input hashes match; module objects have no mutable storage or undefined helper. Wall 0.934276 s, CPU 0.000260666 h, cgroup peak 27910144 B. No actual capture or hook definition occurred. Next: separate A53 RAM-only ABI/frame/instruction/lifetime qualification. Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-capture-record-ram/report.json`.
