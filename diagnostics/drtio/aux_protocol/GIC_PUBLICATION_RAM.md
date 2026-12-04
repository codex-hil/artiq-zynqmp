2026-12-04 A53 qualification: S10 job `20261204T213040Z-36d26317`
PASS7210 using the exact hash-bound native model vector header, default/zero,
constructor-off, consumer-off and negative assertion exit99/empty output.
Twelve inputs/six ELF hashes and outputs verified. Slot ABI344B/align8,
state0/owner8/record16, diagnostic280B, all19 layout/enum values match.
Adapter has no mutable module data, privileged/FP/indirect-call instructions;
only undefined dependencies are gcr_build/grd_decode. Default/zero text identical.
Own frames: begin/fail0B, finish/take32B; constructor/decoder0B; test main2016B,
helpers separate. These are not a production aggregate or nesting budget.
Workload exit0; wall3.179052s, CPU0.0008875125h,
process peakRSS36800KiB, cgroup peak28594176B. Actual accounting/artifacts
retained. Test source adds conditional Linux-user support/pass reporting only;
product unchanged. Prior native evidence binds the original test source hash.
No hook, atomics, actual exception capture, live retrieval or hardware admission.
Next safe step: read-only retained image RAM placement/cache-visibility review
for a potential diagnostic slot; no linker/runtime/hardware changes.

2026-12-04 qualification update: S10 job
`20261204T211714Z-7d5dbe8a` PASS7210 under native ASan/UBSan.
2401 histories x3 transitions plus7 direct boundary checks; default/zero,
constructor-off, consumer-off and forced assertion controls passed. Nine inputs,
six binaries, mode outputs and generated vector-header hash verified. Workload
exit0; wall4.288142s, CPU0.0008457064h, process peakRSS36480KiB,
cgroup peak32878592B. Full logs/vectors/binaries retained on NVMe with hashes
and actual queue accounting. No A53, concurrency or hardware claim.
Next separate-unit A53 ABI/instruction/stack qualification against the same
model vectors, keeping the production hook and physical backend absent.
Preparation details below describe the tested scope.

# Default-off serialized RAM publication adapter — preparation

S10 job `20261204T211714Z-7d5dbe8a` QUEUED behind an existing task.
Nine explicit input hashes verified. No compiled-test/PASS or A53 claim.

`gpr_begin`, `gpr_finish`, `gpr_fail`, `gpr_take` operate only on caller-owned
stable accessible aligned RAM. Enable `GPR_ENABLE_RAM_ONLY=1` explicitly;
default/zero return DISABLED without touching objects. Caller preinitializes an
EMPTY slot before exposure; there is no initialization/rearm API. The numeric
owner is a logical declaration, not authentication or an interrupt-safe lock.
The implementation uses ordinary writes; concurrency is explicitly unsupported.

Preflight checks buffer sizes/alignment/extents/aliasing before state access or
mutation. A buffer error preserves WRITING rather than consuming it a second
time. A valid begin already consumes the slot. Correct-owner finish delegates
to the qualified constructor: refusal (including disabled constructor) enters
FAILED; success enters READY. A disabled/refused diagnostic read leaves READY
and old output intact; only successful current take reaches TAKEN. No operation
returns TAKEN/FAILED to EMPTY. Nested/repeated begin refuses without modifying
the outer slot. Invalid state refuses without mutation. No retained borrowed
pointer, actual hook, cache operation, handler or retrieval backend is supplied.

Prepared native ASan/UBSan tests generate 2401 histories (seven initial states,
seven operations, depth3) against the independently qualified immutable model:
7203 transition checks plus seven direct buffer/alias/malformed tests =7210.
Model `short` represents constructor refusal; the C vector uses unsupported
source0 with valid buffer sizes so it reaches that semantic failure. A genuinely
short C buffer is separately checked as untouched preflight refusal. Constructor
and consumer disabled modes, default/zero and forced assertion are separate.
No unknown/rearm public function exists, so model unknown/rearm operations are
omitted from C histories; terminal begin refusal still checks no rearming.

Next collect the existing job, diagnose any failure, then add any missing
boundary controls and perform separate A53 ABI/instruction qualification.
This adapter does not validate live capture, multicore/nested exceptions,
physical readout after a nonreturning handler or recovery safety.
