2026-12-04 A53 qualification update: S10 job
`20261204T202021Z-4ea10712` PASS4243 (3595 base + 648 edges),
default/zero and two forced assertions exit99/empty output. Nine input hashes,
eight ELF hashes and outputs verified. Output ABI280B/align8/all14 descriptor
values matched; consumer own frame0B, constructor0B. Harness base reject944B/
main1888B and edge reject352B/main1856B; helpers reported separately. These
are not production aggregate stack bounds. Consumer module has no mutable
storage/undefined helpers/FP/SIMD/privileged instructions; default/zero text
identical. Workload exit0; wall3.295665s, CPU0.0009191828h,
process peakRSS34560KiB, cgroup peak25452544B. Full artifacts retained on NVMe
and accounting collected on HP. Linux-user QEMU only, not EL3 or physical proof.
No production hook, handler, MMIO or recovery admission was introduced.
Next safe step: private synthetic wrapper/owned record/diagnostic composition
with independent output surviving both frame and intermediate-record poisoning.

2026-12-04 edge qualification update: S10 job
`20261204T195858Z-de963e8c` PASS648 under ASan/UBSan, default/zero and
forced assertion controls passed. Original six inputs verified against commit
`a0ad553`; four binaries and mode outputs verified. Workload exit0,
wall2.885653s, CPU0.0004665636h, process peakRSS34160KiB,
cgroup peak29319168B. Immutable original test inputs are distinct from the
later conditional A53 source revision. Controller verified dependency evidence
and submitted exactly one A53 job `20261204T202021Z-4ea10712` (QUEUED).
Nine A53 input hashes verified. No A53 or hardware PASS yet.

2026-12-04 qualification update: native base job
`20261204T175107Z-f16d258d` PASS3595 controls under ASan/UBSan, default/zero
PASS, forced assertion abort correctly detected. Six source and four binary
hashes verified. Workload exit0; wall2.870542s, CPU0.00045872h,
process peakRSS33280KiB, cgroup peak29483008B. Accounting retained.
Edge job `20261204T195858Z-de963e8c` is QUEUED behind existing tasks,
not yet executed; six inputs hash-verified. Activity category research and
specific activity description recorded in its queue spec. A53 remains NOT_RUN.
The preparation notes below describe their historical pre-qualification state.

# Default-off owned record diagnostic decoder

Implementation prepared; qualification pending on the HP/S10 queue.
The current report records the explicit six-file source allowlist and hashes.
Submission is waiting for the controller lock; no job ID or PASS is claimed.
Do not duplicate the existing submission.

`grd_decode` requires `GRD_ENABLE_RAM_ONLY=1`. Default and explicit zero
return DISABLED without touching supplied buffers. Enabled mode checks sizes,
alignment, extents, overlap, current constructor status and supported metadata
before writing. It decodes 22 little-endian integer slots and copies raw context
into an explicitly unverified field. Saved/interrupted SP values and known flags,
banked-known and all admission/action flags are zero. No target field exists.
Unsupported nonzero provenance metadata is rejected. This is diagnostic data,
not capture authentication or permission to recover.

Current status alone cannot establish freshness; integration needs a fresh
per-invocation ready flag and publication discipline. Disabled/refused calls
preserve old output, which must not be published as a new result. Buffers must
be accessible stable serialized caller RAM; integer pointer checks cannot prove
accessibility or atomicity. No MMIO/callback, live address dereference, handler,
production hook or exception-return operation is added.

Prepared native ASan/UBSan tests cover both source kinds/all saved-slot bit flips,
metadata bit flips, invalid current statuses, lengths, overlap, alignment,
short inaccessible input and output preservation; default/zero and a deliberately
failing assertion are separate modes. They have not yet produced a result.
After native qualification, broaden relevant lifetime/stale/guard controls and
qualify the separate unit ABI/instructions on A53 before considering integration.

## Prepared follow-up edge suite

`test_gic_record_diagnostic_edges.c` and its separate S10 runner are prepared,
not submitted or executed. They add 648 expected controls covering raw context
bit copies without provenance promotion, stale outputs across successful and
refused invocations, source poisoning followed by PROT_NONE, a record ending
at an inaccessible page, an output ending at an inaccessible page, and output
misalignment with unchanged backing bytes. Default/zero use inaccessible inputs
and outputs. A separate forced assertion checks test failure detection.
Original six submitted source files remain hash-identical. Inspect the first
native job result before dispatching this follow-up; no duplicate is needed.

## A53 preparation (not executed)

The edge job remains queued. A separate runner is prepared for both suites:
3595 base + 648 edge controls, enabled/default/zero/forced-failure modes.
It separately compiles the consumer, constructor, test and private Linux-user
support. A 14-word descriptor checks the 280-byte output layout/alignment and
field offsets. It audits module symbols, mutable data, undefined helpers,
privileged/FP instructions and individual compiler stack frames, and compares
disabled/zero text. The actual tests and descriptor are not yet qualified.
The runner's Python syntax was parsed locally; no local build was performed.

The two test sources now have conditional A53-only support includes and pass
reporting; no product module changed. Prior native evidence remains tied to its
original six hashes, retained in the immutable jobs and collection. This source
revision requires its own A53 evidence. The support copy is generated from the
qualified test helper, with the expected count and diagnostic ABI descriptor
changed explicitly. No production hook is defined. Dispatch only after examining
the existing native edge result; add the recorded activity fields to the task.
