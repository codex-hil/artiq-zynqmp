# Foreground GIC cursor mock

`gic_observer_cursor_mock.h` is an isolated header with no device backend or
firmware hook. Default-disabled arm returns DISABLED without callbacks or
buffer clearing. `GOC_ENABLE_MOCK_ONLY` enables only the test cursor API.

Caller provides private static zero-initialized cursor storage (5272B on the
native tested ABI). Arm copies immutable callback metadata once. There is no
reset/rearm API. The caller must serialize ordinary foreground access; the
active flag only refuses recursive calls and is not an IRQ/thread lock.

`goc_step(cursor, worker_blocked)` performs at most one context/register
callback OR clears at most64 staging bytes. Blocked turns pause optional work;
existing network/worker services are the caller's independent responsibility.
Clearing is incremental before reading, so the caller does not synchronously
clear the5224B result on every turn. Each security context precedes that view's
TYPER and bounded geometry-derived register sequence.

A failed callback, malformed context, narrow/reserved value or geometry mismatch
enters terminal FAULT. Valid is revoked immediately; partial staging remains
private without an unbounded error clear. No callback follows terminal error.
A completed result is synthetic only. `goc_publish` returns a const pointer
only while complete and valid. A blocked publication permanently withdraws it;
resuming eligibility does not rearm the cursor. A blocked step also withdraws
an already completed result. Callers must check publication freshly before use:
previously copied data/pointers cannot be retroactively revoked.

Callbacks must be bounded and nonblocking. A callback-count limit is not a
wall-time limit or AXI hang recovery. No callback may alter the cursor storage,
invoke live MMIO, switch security, mask IRQs or perform recovery/network I/O.
Only the explicit recursive API refusal is exercised by these mock callbacks.
This sample is not two independent bookends or authenticated CPU/bank context.

The native suite interleaves network/worker sentinels before each cursor step,
pauses periodically, injects errors at every context/register boundary across
all32 geometries, checks recursive arm/step/publication, malformed values,
geometry mismatch, repeat arm and stale publication. Nonzero address-dependent
words match the earlier synchronous mock bank contents for all geometries.
These sentinels do not establish physical service latency or worker quiescence.
Three intentional defects (128B clear budget, priority-address shift and stale
publication) must be refused. ASan/UBSan covers the valid implementation.

Reproduce:

```sh
python3 diagnostics/drtio/aux_protocol/run-gic-cursor-mock.py \
  --work /srv/codex-hil-nvme/NEW-UNIQUE-DIRECTORY --output REPORT.json
```

Next isolated qualification: A53 compile/QEMU of this cursor with static storage
and RAM callbacks, including its actual callback/helper/caller stack frames.
Do not transfer the earlier synchronous observer's192/208B frames or496B test
budget. No retained runtime modification, live backend or deployment is included.

## A53 cursor qualification

The shared suite can build with `GOC_TEST_A53` and the separate
`gic_cursor_a53_support.c` Linux-user helper. It uses only bounded RAM
memset/memcmp (maximum5272bytes) and write/exit syscalls. This helper is not
a firmware libc replacement. All43361 cases pass under Cortex-A53 QEMU;
forced assertion exits99 withoutPASS. Native sanitizer/mutant regression
also passes after the test-only A53 adapter was added.

Actual linked own frames: step144B, RAMread96B, context48B, tick64B,
main304B, memset/memcmp16B each, assertioncheck0B. The deliberate rejected
recursive step still consumes its own144B frame before returning BUSY.
No production aggregate budget is claimed. The old synchronous observer's
192/208B frames and496B test budget do not apply here. No undefined helper
symbols, FP/SIMD or privileged instructions occur; SVC is confined to the
Linux-user write/exit test support. Three indirect sites are RAM callbacks.

Next safe work: prepare a separate copy-only, default-off foreground no-op
hook at the reviewed retained main-loop location and compare default-off
object text/relocations with the retained object. Do not edit the retained
application, bind GIC callbacks, enable the cursor, or deploy any firmware.
