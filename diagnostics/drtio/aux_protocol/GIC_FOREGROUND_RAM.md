# Exact copied main linked to RAM-only foreground sentinels

This test links the exact default-off/enabled-unbound main objects from the
previous copy-only qualification. It does not rebuild or edit those objects.
All unresolved BSP/lwIP/management/debug/worker functions are defined by
`gic_foreground_ram_harness.c` as RAM-only sentinels. No real platform, timer,
network driver, mailbox or RTIO implementation is linked. The result is a
Linux-user A53 QEMU test ELF, not a deployable firmware image.

The retained main executes its actual setup and final-loop instructions;
startup services return controlled fake values. Fake DHCP supplies a nonzero
IP, avoiding a live DHCP/network transaction. Sentinel stages require TCPfast,
TCPslow, input, transfer, workerpoll, then the copied observer placeholder.
Every case runs1200 final-loop turns. Flags are set by sentinels, not interrupts.
The enabled placeholder arms/steps only the private RAM cursor and has no
GIC backend or export endpoint.

| Enabled case | Test behavior |
| --- | --- |
|0|Healthy cursor completes; network/worker ordering preserved|
|1|Periodic worker blocking pauses cursor; a later block withdraws completed result|
|2|Unavailable context fails closed|
|3|First register failure fails closed|
|4|Middle register failure fails closed|
|5|Final register failure prevents publication|
|6|Explicit post-ready blocked publication permanently withdraws result|
|7|Permanent worker block keeps cursor paused while services continue|

Default-off cases0/7 require zero cursor callbacks. A negative links the
unchanged default-off main with a harness that expects the hook: missing
invocation fails99 withoutPASS. The first periodic-busy test expectation was
corrected: a block after completion withdraws the result permanently; it must
not remain healthy or automatically rearm. No cursor code changed for this.

Preexecution ELF hashes and original main-object hashes are verified. Function
allowlists exclude unreviewed driver code. No undefined symbols, FP/SIMD or
privileged instructions occur; SVC is limited to test write/exit. Own frames
for this link: cursor144B, RAMread48B, context32B, callback-entry32B, hook64B,
memset16B. Retained main's80B frame is unchanged. Rejected recursion still
consumes a cursor frame; no production total-stack bound is claimed.

Results demonstrate mock call ordering and callback/clear-work limits only.
They do not prove physical management latency, current image/bank/security
identity, worker quiescence, IRQ/FPU nesting or hardware recovery. Retained
runtime and boards remain untouched.

Reproduce execution using the retained unique artifact directories:

```sh
python3 diagnostics/drtio/aux_protocol/run-gic-foreground-ram.py \
  --artifacts /srv/codex-hil-nvme/gic-foreground-ram-20261204-v3 \
  --copy-artifacts /srv/codex-hil-nvme/gic-foreground-copy-20261204-v1 \
  --output REPORT.json
```

Exact private build.sh and command arrays are retained in the artifact root
and evidence receipt. They use the existing Dell compiler/retained headers;
there are no installation or shared-job changes.

Next safe work: separate the RAM-only foreground adapter from this sentinel
harness, retaining default-off behavior and single-use ownership. Qualify its
API without binding a live backend, changing retained firmware or deploying.
