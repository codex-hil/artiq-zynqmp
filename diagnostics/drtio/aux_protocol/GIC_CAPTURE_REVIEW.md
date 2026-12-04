# GIC capture transport review — 2026-12-04

Status: OFFLINE REVIEW; no live collector selected or admitted.

The mock reader and bookend orchestrator return synthetic snapshots only. Their
fixed mock timestamps, declared security labels and supplied image digest must
never be reused as evidence of a physical capture. Matching bookends cannot
exclude changes and restoration between samples (ABA), IRQ preemption or an
incorrect address-space/security-bank mapping.

## Existing transport findings

| Source inspected | Actual scope | Why it does not supply the required capture |
| --- | --- | --- |
| `boards/genesys_zu-5ev/2_firmware_a53/src/lib.rs`, management configuration dispatch | IP/MAC/board/runtime mode/kernel state/RTIO counter; unknown key returns error | No GIC dump, current EL/DAIF or running-image digest endpoint |
| `scripts/probe_a53_register_definitions.tcl` | Cable-filtered CPU0, `rrd -defs` metadata | Register definitions are not live register values or security-view provenance |
| `scripts/probe_apu_reset_state.tcl` | Cable-filtered PSU/AP0 reads of reset control | No proof that AP0 selects CPU0 GIC bank/security view or current CPU context |
| `scripts/probe_ethernet_counters_jtag.tcl` | GEM statistics, explicitly clear-on-read | Reads alter counters; not an acceptable GIC capture fallback |
| `scripts/probe_rtio_jtag.tcl` | Stops four cores, modifies PS/PL controls and schedules events | Disruptive bring-up test, not a read-only runtime observer |
| `scripts/run_a53_runtime.tcl` | CPU0 stop/reset/download/start | Runtime replacement, not an attach-only capture |

These are source observations, not proof of what is currently loaded. Existing
Tcl scripts rely on parent lease ownership; none is permission to bypass the
canonical Genesys lease. No script above was executed during this review.

## Prerequisites before any live binding

1. Reconcile current board identity, runtime ELF/PL hashes and restoration recipe
   with the actual owning thread. A retained file hash is not current-image proof.
2. Hold `/home/codex-hil/.cache/genesys-210383B7F02DA.lock` throughout every
   JTAG/UART/network/reset access, validation and any approved restoration.
3. Establish an evidenced access path for CPU0 and the actual security view.
   Reading the same addresses twice with different labels is not two views.
   Do not change SCR/security state, halt CPU or mask IRQs merely to satisfy a
   schema. If only one view is accessible, report incomplete evidence.
4. Capture current EL/DAIF at the point of observation; account for sampling
   interference. A foreground callback context does not describe IRQ entry.
5. Independently review every register's access semantics against applicable
   architecture/vendor documentation before implementing MMIO. The mock
   allowlist is not a hardware side-effect certification. Exclude acknowledge,
   EOI/deactivate, writes, pending clearing and force-memory-access modes.
6. Use bounded storage, reads and transport timeouts; no retry after first read
   failure, no partial-success publication. Record real times and provenance.
7. Keep structural completeness separate from IRQ nesting/FPU/stack, worker
   ownership, clock/link, management availability and recovery qualification.

## Concrete next offline work

Design a standalone, default-disabled observer interface with explicit register
and context callbacks, bounded output storage and a typed INCOMPLETE result for
unavailable views. It must not add an unrestricted network memory-read endpoint
or silently patch retained BSP/firmware. First qualify its memory layout and
callback-failure behavior offline. Actual bank semantics and deployment remain
separate gates; do not generate or run a live collector from mock code.

## Mock C interface delivered

`gic_observer_mock.h` is disabled unless `GMO_ENABLE_MOCK_ONLY` is defined.
It contains no MMIO/backend or deployment hook. Single-sample two-view storage
is 5224 bytes on the tested native ABI; maximum register callback count1290.
Context-unavailable returns INCOMPLETE; any failed observation clears partial
bank storage and valid. This is not a two-bookend collector, callback watchdog,
thread-safe API or stack qualification. Callers must provide exclusive
nonaliasing storage and bounded mock callbacks. Native ASan/UBSan tests cover
all32 geometries and every callback failure boundary. Next is differential
C/Python coverage/value checking, not hardware binding.

## Differential mock qualification

`test-gic-mock-differential.py --work NEW_NVME_DIRECTORY --output REPORT`
compiles `gic_mock_differential.c` with native GCC/UBSan. The C harness invokes
`gmo_observe` twice into separate static buffers. Python independently generates
address-dependent nonzero fixture words and runs the existing bookend reader;
it does not replay C output as its own input. Both address/order/value traces
and CPU/EL/DAIF contexts must agree. All32 TYPER geometries use two distinct
seeds; every after-sample word at32/224/1020 slots is individually changed in
either view and must prevent success. Deliberate priority-address and CPU-order
mutants must fail the oracle. The comparison and stdout exporter are test-only;
no C production bookend collector or authenticated context backend is implied.

Next isolated target qualification should establish A53 compile/ABI and stack
frames of this mock interface with explicit static result storage. This cannot
qualify real GIC access semantics, live bank selection, IRQ nesting or recovery.

## A53 compile-only results

ARM GNU13.2 Cortex-A53/mgeneral-regs-only/O2 probe: result5224B, staticpair10448B;
array base alignment64, second result stride5224 (natural alignment only).
Enabled observer own frame192B, wrappers tail-call with0B frames. Disabled
wrappers32/16B. External memset and three indirect callback callsites remain;
these callee stacks and caller/IRQ/FPU nesting are excluded. Object contains
no FP/SIMD/system instructions under the tested compiler flags. No program
was linked/executed/deployed. Next qualify RAM-only callbacks/helper and
mock behavior under A53 QEMU; no live MMIO binding is authorized by this audit.

## A53 Linux-user mock execution

Shared C suite passed enabled43170/default-disabled2 cases under Cortex-A53
QEMU; forced assertion returns99 withoutPASS. Native ASan/UBSan regression
also passes after moving test result guard to static storage. No libc or
unresolved symbols: linked test helper memset is bounded to5224bytes and has
a16B frame, check0B, context0B, RAMread80B. This particular linked observer
has208B ownframe (the earlier compile-only192B does not transfer). Testmain208B
gives conditional496B along main->observer->RAMread->check; disabledtest96B.
These are test-call-chain numbers, not IRQ/FPU/production stack qualification.
The only SVCs are Linux-user test write/exit; no GIC/MMIO instructions execute.

Mock qualification is complete at this scope. Next review primary vendor/Arm
documentation for register read side effects and security/CPU bank selection;
no live collector follows automatically from these tests.

## Primary documentation follow-up

See [GIC_ACCESS_SEMANTICS.md](GIC_ACCESS_SEMANTICS.md) for cited Arm/AMD
findings and project decisions. Explicit forbidden-address metadata now also
contains AMD DIR0xF9030000 and AEOIR0xF9020024; the exact read allowlist already
excluded both. Validator36 controls and reader6567 regression pass. Live
backend remains unadmitted. Next is a separate provenance-aware capture-v2
manifest; the existing mock-v1 format is retained as synthetic qualification.
