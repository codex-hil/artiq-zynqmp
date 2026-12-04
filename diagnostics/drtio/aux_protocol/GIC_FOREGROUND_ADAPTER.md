# Private RAM-only foreground adapter

The adapter is separate from the sentinel harness. Its public API is
`goa_arm(callbacks)`, `goa_poll(worker_blocked)`, `goa_peek(worker_blocked)`.
No API accepts an arbitrary address, exports a transport, selects a GIC bank,
resets the cursor or implements a hardware callback.

Default build (GOA_ENABLE_RAM_ONLY undefined or zero) has only disabled/null
returns: the tested native object has zero BSS and zero undefined symbols.
The enabled RAM-only build owns one private64-aligned cursor5272B. It copies
callback metadata once. Both callback functions and opaque state must remain
valid, immutable and bounded for that owner. The module has no rearm API;
repeat arm returns ALREADY_ARMED even after completion/fault. Invalid initial
arm also consumes the instance. Only a fresh independent process/image creates
a new owner; tests use fresh processes rather than exposing a test reset.

State mapping distinguishes IDLE, PROGRESS, BUSY(recursion), READY,
WITHDRAWN, INCOMPLETE(unavailable callback), FAULT and ALREADY_ARMED.
Polling delegates one bounded cursor operation. Worker blocking pauses an
unfinished capture and permanently withdraws an already completed result.
Peek does not perform reads; blocked peek revokes readiness. Reentrant
arm/poll refuses BUSY and peek returns null. Ordinary foreground serialization
is required: this guard is not an interrupt lock or concurrent publication API.

The returned pointer refers to private staging, is const, and requires a fresh
peek before use. Already copied data/pointers cannot be retroactively revoked.
No image/context/security authenticity or physical timing is implied by READY:
the result is always the existing synthetic mock type.

Twenty native ASan/UBSan fresh-process cases cover disabled/enabled builds,
32/224/1020-slot healthy capture, unavailable/failed reads, malformed context,
callback reentry, periodic/permanent worker blocking, null initial arm,
refused callback rebinding and post-ready withdrawal via poll/peek. Three
intentional mutants (repeat arm, stale readiness status, early publication)
must fail. The disabled object is checked for absent BSS/undefined symbols;
the enabled owner symbol must stay local.

Native enabled object may use host fortify/stack-protector helpers; this test
does not qualify its target codegen or stack. No prior A53 cursor/test frame
budget transfers to the new adapter translation unit.

```sh
python3 diagnostics/drtio/aux_protocol/run-gic-foreground-adapter.py \
  --work /srv/codex-hil-nvme/NEW-UNIQUE-DIRECTORY --output REPORT.json
```

Next isolated qualification: compile/link the separate adapter under A53 QEMU
with RAM callbacks, check default-off BSS/callback absence and actual wrapper/
cursor/helper frames. Preserve existing source-copy equivalence. No retained
firmware source edit, runtime hook binding, live backend or deployment occurs.

## A53 separate-module qualification

Thirty fresh Linux-user Cortex-A53 cases pass across enabled, default-disabled
and explicit-macro0 builds. The forced-assert variant exits99 withoutPASS.
The shared native sanitizer/three-mutant suite also passes after adding the
test-only A53 entry/support path.

Default-disabled/explicit0 adapter .text bytes match; both object BSS sizes
are0 and neither has undefined dependencies/callback calls. Enabled object
has one local owner5272B with BSS alignment64. Actual linked own frames:
arm0B, peek0B, poll160B (cursor inlined), testentry64B, RAMread64B,
context48B, testmain96B, boundedmemset16B. A recursive rejected poll consumes
its own160B frame. No production aggregate stack budget is implied. The
Linux-user memset helper refuses any request over64B.

No undefined ELF symbols or FP/SIMD/privileged instructions occur. SVCs are
only write/exit test support. Code/source/ELF hashes are bound before execution.
No physical GIC, timer, IRQ, worker or network driver executes in this test.

Next isolated composition: link this separate adapter into the existing copied
main + RAM service sentinel harness. Recheck service ordering, busy/failure/
withdrawal behavior and original default-off object equivalence. Keep all
callbacks RAM-only; do not edit retained sources, bind live MMIO or deploy.
