# Virtual saved-state continuation model

This model transforms immutable Python snapshots only. It is not the BSP's
exception-stack layout and does not read/write CPU registers, exception frames,
RAM output buffers, handlers or hardware. Every result keeps runtime/hardware
admission, physical completion and recovery-performed false.

## Binding to the compiled specimen

`load-abi-fixture.json` was derived from the previously hash-verified,
unexecuted inspection ELF. It records that ELF's hash, exact 36 text bytes and
entry/load/recovery/end symbols. The model requires all nine instruction words
and fixed offsets (0/12/28/36), a matching image hash and fault binding, and
well-formed bounded addresses. It does not infer a generic instruction skip.
The declaration model's exact syndrome/instruction/identity/context/request,
active-load, no-nesting and synthetic recoverability requirements also apply.

The snapshot must have ELR at the load label, X1 equal to the fixed TYPER
address, X2 equal to a declared private output pointer, X30 equal to a declared
aligned caller return outside the specimen, and a nonzero aligned SP. The
private RAM declaration must fit the four-byte output, exclude the specimen
and GIC block, and not overflow. Declared ranges/hashes are not authenticated
mapping, ownership or loaded-image evidence. The narrow saved-mode fixture is
low five SPSR bits `0x0d`; no other PSTATE validity/RES0 interpretation is made.

## Only permitted model edit

For an exact synthetic match, `MOCK_ELR_EDIT_ONLY` returns a new virtual
snapshot whose ELR equals the compiled recovery label. Every other field is
preserved: all X0–X30 values, SP, SPSR (including flags/masks), Q0–Q31, FPCR,
FPSR and the four-byte output value. X0 is not changed to an error by the model:
the unexecuted continuation code would do that later if a real exception
return were ever separately admitted. No retry or output store is simulated.

On any invalid/unrelated/ambiguous input, `DELEGATE_PREVIOUS` returns the exact
original snapshot object. This label does not call or replace a handler.
The first attempt consumes the model instance even on refusal; every later
attempt refuses with `CONSUMED`. There is no reset/retry method. Python state
and immutable records are test mechanisms, not atomic exception ownership or
security isolation.

## Verification boundaries

S10 tests exercise individual bits across GPR/SIMD/status/output fields,
requiring either exact preservation or refusal for guard registers. They also
mutate every text byte bit, symbols, PC/FAR/context/request/exception kind,
private RAM/caller bounds, malformed records and repeated use. Refusal must
preserve object identity; acceptance must change ELR only. Caller input records
must remain unchanged in both outcomes.

This does not qualify actual exception entry/return, stack slots, register
capture precision, nesting, platform recoverability, MMIO completion or real
service coexistence. The next safe step is a read-only audit of the actual BSP
A53 synchronous entry/dispatch/save/restore layout and ELR/SPSR ownership against
this abstract model. No handler or firmware deployment follows automatically.

S10 job `20261204T154037Z-7c93b9cc` was collected with exit 0: **7,027 virtual
cases PASS**, comprising 6,103 ELR-only model edits and 924 unchanged refusals.
Five input hashes match, including the compiled-code fixture. Wall 0.874802 s,
CPU 0.000242774 h, cgroup peak 21,159,936 B. No recovery or generated-code
execution occurred. Evidence:
`evidence/genesys-master-integration-2026-12-04/master-gic-saved-frame/report.json`.
