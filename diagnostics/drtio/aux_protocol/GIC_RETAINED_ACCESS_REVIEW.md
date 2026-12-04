# Retained CPU0 GIC access review — 2026-12-04

The retained file permits a static mapping review, but does not yet support a
bounded live observer. A failing load reaches a nonreturning synchronous
exception handler. No MMIO/backend or exception handler was installed or run.

The review script accepts only the retained ELF SHA-256
`29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3`.
It reads ELF section bytes and symbols, hashes nine relevant source files and
records bounded disassembly snippets. This is local file analysis, not a
research build, regression workload on S10, or physical measurement.

## Mapping in the file

For both `0xf9010000` and `0xf9020000`, the ELF page-table walk is:

| Stage | Table | Index | Descriptor |
| --- | --- | --- | --- |
| L0 | `0x5d000` | 0 | `0x5e003` |
| L1 | `0x5e000` | 3 | `0x63003` |
| L2 | `0x63000` | 456 | `0x600000f9000409` |

The resulting 2 MiB identity block starts at `0xf9000000`, has AttrIndx 2,
NS descriptor bit 0 and both execute-never bits set. The startup literal for
TTBR0_EL3 is `0x5d000`; MAIR_EL3 is `0x000000bb0400ff44`, whose byte 2 is zero.
The retained BSP describes this entry as Device/strongly ordered and its MAIR
byte as Device-nGnRnE (`translation_table.S`:85,255; `boot.S`:293–303).
Mapping a block does not make every address within it an allowed observer
register. The existing per-register whitelist and side-effect exclusions remain.

These are static file contents. They do not prove the live TTBR/MAIR/SCTLR,
loaded image, CPU bank, security transaction attributes or device response time.
The observer must not change translation, SCR, DAIF or security state to obtain
a sample. The other security view remains unavailable.

## Startup and exceptions in the linked image

The retained entry at `0x9b4` examines CurrentEL. Its EL3 path configures
VBAR_EL3 and proceeds to startup; the EL1 branch at `0xab8` goes directly to
the error self-loop at `0xabc`. The linked vector reads ESR_EL3. This establishes
the file's startup configuration, not the current CPU's EL/DAIF.

For non-FPU synchronous exceptions the vector calls `SynchronousInterrupt`.
That dispatch uses slot 1 of `XExc_VectorTable`; the initialized ELF pointer
is `0x5474`, `Xil_SyncErrorHandler`. Its code is a NOP followed by an unconditional
self-branch at `0x5478`. The SError handler also self-branches, at `0x5480`.
The source default synchronous handler ends in `while(1)`
(`arm/common/xil_exception.c`:260–302); `vectors.c`:145–149 performs dispatch.
The application interrupt setup registers IRQ handling, not a recoverable
synchronous MMIO fault callback (`app/src/platform_zynqmp.c`:197–232).

The vector also has a distinct lazy FPU path. Its behavior must be preserved;
the observer's integer-only compilation does not qualify IRQ/FPU nesting.
A C callback return code cannot catch a CPU exception. Merely returning from
a replacement handler would not establish safe recovery from the faulting
instruction. No replacement is proposed for deployment by this review.

The ELF reserves `0xa000` bytes for the EL3 stack. That is a reservation, not
measured free space or a production stack bound. Prior RAM frame results do
not include real interrupt nesting, FPU handling or real service callbacks.

## Next step and admission limits

The next safe step is a RAM-only specification/model of a narrow fault
admission predicate: active observation, exact expected load instruction PC,
expected fault class and valid matching address, fixed CPU/view/image identity,
and a predeclared recovery destination. Unrelated or ambiguous exceptions must
retain the prior handler behavior. Do not equate synchronous-fault recovery
with recovery from an asynchronous SError or a stalled bus transaction.

A live backend still requires qualified exception recovery and bus-completion
bounds, current loaded-image/CPU/security/context evidence, a current board
lease and restore qualification, and real network/worker/IRQ/FPU coexistence.
The specification/model itself does not admit a handler installation, register
read or firmware deployment. No missing cable, voltage or hardware fault is
being bypassed.

Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-retained-access-review/`.
