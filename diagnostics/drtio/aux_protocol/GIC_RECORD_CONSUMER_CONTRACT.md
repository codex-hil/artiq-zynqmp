# Owned capture record consumer contract — 2026-12-04

Status: reviewed source-bound specification; consumer not implemented.
Source hashes and review findings are in
`evidence/genesys-master-integration-2026-12-04/master-gic-record-consumer-contract/report.json`.
No build, execution or hardware validation was needed for this read-only review.

## Required distinction

`GCR_COPIED_UNVERIFIED` means this call copied bytes, not that an exception
occurred on the target. Neither source-kind label authenticates capture.
A consumer may expose a diagnostic integer-slot view but must never promote
this record to recovery admission, a return target or a hardware observation.
The existing proposal packet requires evidence the record does not contain.
There is no implicit record-to-proposal conversion.

## Diagnostic-only interface requirements

A future RAM-only consumer is default-disabled. Caller provides stable,
accessible, aligned typed objects with sizes, disjoint output and serialized
access. Validate pointer extents, sizes and overlap before reading fields.
Require the current constructor status, schema 1, frame length 176, context
length 56 and source kind 1 or 2. Disabled/refused calls leave output unchanged;
caller must inspect the current consumer status before publication. A stale
successful constructor status cannot prove freshness: status is caller-supplied,
not an authenticated token. Integration must keep a per-call ready flag cleared
before capture and publish once from that invocation only.

Require all identity-known and admission/action flags zero, image digest zero,
and request ID zero. Nonzero values are unsupported and rejected, even when
plausible. Rejecting such values detects unsupported input; accepting all-zero
values still confers no authenticity. A mutable RAM record is not a security
boundary and has no concurrency/atomic-publication guarantee.

Decode only the audited 22 integer slots. X20–X28 are absent. Raw ELR, SPSR,
ESR, FAR, MPIDR, CurrentEL and handler DAIF may be shown as unverified diagnostic
words. Do not convert them into a trusted banked context or recoverability
claim. FAR validity stays unknown; MPIDR does not establish capture CPU;
CurrentEL encoding 12 does not prove security view. Handler DAIF is not the
interrupted mask; the latter is represented by raw SPSR only.

The record does not retain original saved SP. Its own address, X29/X30 values,
or test harness globals cannot supply that missing provenance. Therefore
saved SP and interrupted SP remain unavailable, even if a diagnostic decoder
accepts a numerical placeholder. No placeholder may be reported as a known SP.
Use an output type with explicit unknown flags rather than fabricating one.

## Refusal and next implementation qualification

Any bad schema, size, source, status, nonzero unsupported metadata, overlap or
alignment fails without output mutation. Reuse an old successful output only
as explicitly historical data, never as the new call's result. Check bit-exact
input preservation on every path. No dereference of diagnostic addresses,
callback/MMIO, banked-register read/write, handler installation, ELR change,
retry, reset or production-hook definition belongs in this consumer.

Next implement a separate default-off integer-slot-only diagnostic consumer,
with native sanitizer and A53 tests on S10. Include stale statuses/outputs,
forged metadata, missing SP, all slot bits, bounds, overlap and guard pages.
This qualification would still leave physical capture and recovery unadmitted.
