# Compile-only A53 load/continuation ABI specimen

`gic_fault_load_a53.S` is an isolated source specimen, excluded by default.
The header also declares no entry point unless `GFL_ENABLE_COMPILE_ONLY=1`.
Neither the specimen nor any handler is linked into retained firmware. The
qualification job compiles, links and inspects bytes; it never runs the generated
code, including under QEMU. This is not a live MMIO backend.

## Fixed code and ownership contract

The proposed C signature is `unsigned gfl_typer_probe(uint32_t *private_output)`.
It accepts no MMIO address. Only the fixed TYPER address `0xf9010004` is built
into X1; X2 retains the caller's private RAM output pointer. The exact candidate
load instruction is `LDR W0, [X1]`, encoding `0xb9400020`, matching the synthetic
fault-model fixture. The specimen has nine instructions / 36 bytes:

| Offset | Symbol or operation | Ownership |
| --- | --- | --- |
| 0 | entry; X2 ← X0 | caller's output pointer, required mapped private RAM |
| 4, 8 | construct X1 = `0xf9010004` | fixed register address, no caller override |
| 12 | `gfl_load_pc`: LDR W0, [X1] | only candidate fault PC |
| 16 | STR W0, [X2] | output write on success; store faults are excluded |
| 20, 24 | W0 ← 0; RET | success status, returns through unchanged X30 |
| 28 | `gfl_recovery_pc`: W0 ← 2 | failure status; no store/retry |
| 32 | RET | proposed continuation, never invoked by these tests |
| 36 | `gfl_probe_end` | exclusive end bound |

Only X0–X2 are written. SP and callee-saved registers are untouched. This is an
instruction inspection result, not a production aggregate stack bound.
The recovery address is 16 bytes after the load label in this specimen; it is
explicitly linked and checked, not computed as a generic ELR-plus-instruction
skip. Relocation, instruction and symbol identities must be checked for any
future image before binding. No such binding is installed here.

The future caller would own output lifetime/mapping and single-operation state.
A future exception path would own the saved frame, current image/CPU/view,
exact instruction PC, valid matching fault address/syndrome and platform error
containment evidence. It must preserve SP, X1, X2, X30 and unrelated saved state,
then allow only an explicitly qualified continuation. The existing default
handler does not provide this behavior. An IRQ, FPU exception, SError, store
fault, other PC/address or uncertain context cannot use this continuation.
No code in this specimen edits ELR/SPSR, installs a vector or changes DAIF,
SCR, MMU, GIC configuration or any peripheral control register.

An accepted synchronous fault model cannot establish completion of a stalled
bus transaction or platform recoverability. The output must not be treated as
valid when status is nonzero. Even on the proposed failure path the code is
not a proof that a real failing load leaves the output untouched: precision,
exception return and platform containment remain untested.

## Inspection checks

The S10 runner checks exact instruction words and label offsets in both the
object and linked inspection ELF, disabled/default-zero absence of code and
symbols, no undefined symbols or static data, header hiding by default, integer
register-only code, no stack/callee-saved use or system/control instructions,
and rejection of one-bit corruption in every instruction and moved labels.
It records ELF hashes and compiler commands. No generated entry point is
executed and no CPU fault is injected. Passing this check establishes layout
and the proposed ABI only; it does not admit deployment or a recovery handler.

S10 job `20261204T153440Z-20215688` was collected with exit 0. Exact object/
linked code and offsets matched; 13 instruction/symbol corruptions were refused.
The linked inspection addresses are entry `0x10000`, load `0x1000c`, continuation
`0x1001c`, end `0x10024`. Three source hashes and collected ELF hash match.
Wall 0.251936 s, CPU 0.000071219 h, cgroup peak 19,619,840 B. Generated code
was not executed. Evidence:
`evidence/genesys-master-integration-2026-12-04/master-gic-fault-load-abi/report.json`.
Next: a RAM saved-frame model driven by these symbols, with full-state
preservation controls; no real exception handler or MMIO execution.
