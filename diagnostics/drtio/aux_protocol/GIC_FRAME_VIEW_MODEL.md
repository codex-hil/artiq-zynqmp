# Read-only model of the actual synchronous integer area

This Python adapter model reads an immutable **176-byte** synthetic buffer in
the audited retained BSP layout. It is not a live stack reader, exception
wrapper or handler. It never writes the buffer, a banked register or CPU state.
All hardware/runtime/physical/recovery/handler flags remain false.

## Data with explicit availability

The audited layout fixture comes from the retained ELF hash and records the
22 real slots. Decode reads those little-endian 64-bit words. Its X0–X30 view
uses `None` for X20–X28; no values are invented for unspilled registers, SIMD,
FPU status or output memory. Input length must be exactly 176. IRQ-sized 208 B,
truncated, extended, mutable and malformed buffers are refused.

The `Banked` record is a separate synthetic declaration containing image, CPU,
view, handler EL, ELR/SPSR and same-stack claim. It cannot be marked live. With
no banked record, integer decode still succeeds but ELR, SPSR and interrupted
SP remain unknown; continuation proposal refuses. With the narrow saved-mode
fixture and same-stack declaration, modeled interrupted SP is saved SP + 176.
Alignment and unsigned overflow are checked; this is not live stack provenance.

The retained layout ELF hash identifies the **layout specimen**, while the
separate compiled load ELF hash identifies the **unexecuted code specimen**.
They are different files. Matching these fixtures is not evidence that a live
image contains both or uses this layout. A future unified image would require
its own linked-instruction/vector and capture-identity qualification.

## Unbound proposal only

The single-use reader validates the existing code/fault/private-output/caller
binding, then checks X1 at offset 168, X2 at 144, X30 at 8, and separately supplied
ELR/SPSR. Exact synthetic fault matching remains required. On success it returns
`MOCK_CONTINUATION_PROPOSAL` and a target label; even its returned view retains
the original ELR. It performs no ELR edit, recovery or output-buffer write.
Any invalid/unrelated/ambiguous event refuses with no target. Every first
attempt consumes the reader, including refusal; there is no reset/retry method.
Synthetic image/recoverability/mapping claims cannot establish platform safety.

Decode is independent of proposal. A valid view is diagnostic data, never an
admission signal. Python object/state conventions are not a security boundary,
atomic handler ownership, an execution-time bound or a real exception ABI.

## S10 controls

Tests use the audited slot fixture independently of the decoder table, flip
every bit in every real slot, and require either exact preserved decode or
refusal for changed guard registers. They cover separate ELR/SPSR, all syndrome
bit flips, identity/context/kind/nesting/recoverability mismatches, missing banked
data, wrong lengths including IRQ layout, mutable buffers, malformed records,
alignment/overflow and reuse. Every proposal/refusal must leave inputs unchanged.

Next: port this read-only decoding/availability contract to an isolated,
default-disabled C RAM module and qualify bounds, layout and preservation on
S10. No actual stack capture, vector interposition, banked-register write, MMIO
or firmware deployment is admitted by this model.

S10 job `20261204T155506Z-0daa7bca` was collected with exit 0: **1,658 controls PASS**, 1,276 unbound proposals and 382 refusals. Seven input hashes match. Wall 0.288850 s, CPU 0.000079977 h, runner cgroup peak 20967424 B. No generated-code execution or recovery occurred. Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-frame-view/report.json`.
