# RAM-only single-view executor model

`gic_single_view_executor_mock.py` executes the immutable model plan against
injected RAM callbacks. It is Python modeling code with no MMIO/backend or
firmware integration. Constructor allocation happens outside step polling;
this is not a C memory-layout, byte-clear, stack or real-time qualification.

Each step does one callback OR one payload-word comparison. The view and
capacity declaration are fixed at construction. Only the selected view appears
in the trace; Non-secure ABPR never reaches the read callback. Both initial
and final TYPER values must match the declared geometry before completion.
Beginning/ending CPU0 context must agree within each bookend; context values
also agree across bookends. References/reasons are excluded from value equality.
Callbacks still supply unauthenticated synthetic declarations.

After all callbacks, comparison is incremental, one raw word per turn. The
result is a small copied summary, with other_view=UNAVAILABLE and all physical/
hardware/runtime flags false. Payload staging remains private. Mutating a
returned summary cannot alter the next peek. No missing bank is synthesized.

Read/context error, unavailability, malformed value or changed ending checks
enters terminal FAULT/INCOMPLETE. Cancellation also revokes readiness before
propagating. Terminal states do not call callbacks again. Worker blocking
pauses unfinished work and permanently withdraws completed results. Recursive
step returns BUSY and peek returns null. There is no reset/rearm method; this
is not an IRQ/thread lock or callback-timeout mechanism.

S10 regression specification: all32 geometries and both views, interleaved
network/worker sentinels, periodic/permanent blocking, every callback failure
boundary at32/224/1020 slots for error/unavailable/bad-type returns, explicit
ending context/geometry/payload changes and cancellation. The callback count
per turn is checked. These are software-model tests, never physical results.

Run only through the HP/S10 queue under the current workspace rules. Preserve
the queue job ID, source hashes and accounting, including control/transport
failures. An inaccessible worker must not trigger a duplicate active job or
turn an uncollected result into PASS. No live backend or hardware operation
follows automatically from this prototype.

## Collected S10 result

Existing job20261204T144415Z-870ae1c6 completed with exit0:79controlgroups,
9918exhaustivefailurevariants. All five source hashes match. Wall49.973709s,
CPU49.966934s/0.013879704CPU-h; runner cgrouppeak21180416B. Both runner and
systemd accounting are preserved separately without adding their peaks.
Earlier pre-dispatch/monitoring SSH failures delayed observation/collection;
they were not a workload failure. HP automatic collection completed; this
follow-up fetched that result only, with no duplicate or new workload.

Next safe step is a separate default-disabled C RAM implementation with
bounded static storage/clearing and the same qualified single-view/end-check
semantics. No Python result qualifies target stack, real-time behavior,
current image/security provenance or live GIC access.
