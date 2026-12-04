# Synthetic fault admission model

This model performs declaration matching, not exception recovery. It installs
no handler, reads no registers, modifies no exception frame and emits no return
PC or recovered register value. Even a match leaves hardware/runtime admission,
physical completion and recovery-performed flags false.

## Why a matching syndrome is insufficient

The retained CPU0 file's synchronous and SError handlers do not return. Arm's
architecture notes also warn that a synchronous External Abort can leave the
PE unrecoverable; matching an exception address and syndrome alone does not
establish a safe platform recovery path. See the [Arm architecture known-issues
note, section 2.26](https://documentation-service.arm.com/static/61fbeef72dd99944d05149a2#page=31).
The [Cortex-A53 TRM, ESR_EL3 and FAR register descriptions](https://documentation-service.arm.com/static/5e9075f9c8052b1608761519#page=166)
provides the relevant exception register context. This model does not import
newer-core recovery features into the A53 or claim a generic ESR decoder.

## Narrow synthetic contract

An immutable binding declares an image hash, nonzero request identity, CPU0,
one fixed view, EL3, aligned load/recovery PCs, exact instruction, RO TYPER
address `0xf9010004`, and exact synthetic syndrome. The instruction fixture is
`0xb9400020` (LDR W0, [X1]); syndrome fixture is `0x96000010`. These values are
synthetic test inputs, not observations or proof of a load fault's behavior.
No alternate instruction, access width, destination register, address or
syndrome is admitted by this model. Recovery PC remains only an unverified
binding declaration; no code-range/continuation validation has occurred.

The event must match all binding fields plus handler EL3, synchronous kind,
active-load state, no nested handler and an explicit synthetic recoverability
claim. Numeric fields reject booleans. A matching event returns
`MOCK_MATCH_ONLY`, with unauthenticated-declaration, no-implementation and
no-bus-bound reasons. A recoverability claim is a fixture field, not a way to
authenticate the platform or bypass live admission.

Every ambiguous/malformed/unrelated event returns `DELEGATE_PREVIOUS`.
IRQ, FIQ, FPU and SError events therefore retain the previous-path decision.
This is only a decision label: no existing handler was invoked or qualified.
The event object remains unchanged. Every first classification consumes the
model instance, including invalid or unrelated input; repeated use delegates
with `CONSUMED`. There is no reset/retry method. A later real implementation
would need atomic active-state and nested-exception handling, not Python state.

## Qualification and next boundary

The S10 tests mutate identity/context/PC/FAR/instruction/kind/active/nested/
recoverability declarations, flip each of 64 syndrome bits, reject malformed
bindings, and check mixed unrelated/nested/address failures, input immutability
and single-use behavior. These are RAM declarations, not CPU fault injection.

After results are collected, the next safe step is a compile-only A53
load/recovery ABI contract: fixed instruction and symbol locations, explicit
saved-state ownership, exact continuation bounds and default-disabled linkage.
No MMIO execution, live exception table replacement or firmware deployment is
admitted by this model. Bus-stall completion, real IRQ/FPU/service coexistence,
actual image/CPU/security/context identity and recovery qualification remain
separate requirements.

S10 job `20261204T152947Z-441568f5` was collected with exit 0: **164 synthetic
cases PASS**. Three source hashes match. Wall 0.128483 s, CPU 0.000035473 h,
runner cgroup peak 19,685,376 B. No recovery was performed. Evidence:
`evidence/genesys-master-integration-2026-12-04/master-gic-fault-model/report.json`.
