# Single-view RAM C prototype

This isolated module is disabled unless `GSV_ENABLE_RAM_ONLY=1`. It has no
MMIO implementation, board transport, firmware hook or security transition.
The existing two-view adapter and retained firmware are unchanged.

One arm consumes the instance, including an invalid arm. Each step performs
at most 64 bytes of static staging clear, one callback, or one word comparison.
A fixed requested view is passed to every callback. Non-secure ABPR is omitted
before callback dispatch. Each of two samples has beginning/ending context and
TYPER checks. Raw TYPER must equal the caller's expected value. Context fields
are compared individually; structure padding is not evidence.

Read/context return zero for success, one for unavailable, otherwise error.
Callbacks must return promptly; operation count is not a time bound. Caller
must serialize access. Recursive API calls during callbacks refuse access.
Worker blocking pauses unfinished work and permanently withdraws a completed
result. A fresh peek is required before use; a previously borrowed pointer is
not an independent readiness token. Faulted staging remains private.

The native test unity-includes the source only to reset/inspect private state
between independent cases; there is no product reset/rearm API. Tests cover
all 32 geometries and both views, recursive access, one-operation bounds,
ending context/TYPER and raw payload changes, permanent withdrawal, and
unavailable/error at every callback boundary for 32/224/1020-slot geometries.
Sanitizers and disabled-object checks run through the HP-controlled S10 queue.
These are synthetic software tests, not A53 stack, MMIO latency, live context,
security-bank provenance, service coexistence or physical qualification.

## Ordered trace and A53 qualification candidate, 2026-12-04

The revised C payload sequence follows the independent Python plan: geometry
begin, sorted payload addresses, geometry end, with context at each boundary.
This changes the prior native-qualified source hash; the prior result does not
qualify this revision. `s10-gic-single-view-a53.py` compares all 64 ordered
traces and repeats native sanitizer controls before compiling the unity harness
for Cortex-A53, integer registers only, without libc. It executes under
QEMU Linux-user, checks a forced assertion exits 99, and records static frame
sizes, symbols, instructions and disabled-object text equivalence. The support
SVC instructions implement only Linux-user test output/exit.

Job `20261204T150947Z-c8cda6d6` was queued behind an existing GraviQ build.
No result is claimed until HP collects its artifacts. This remains a separate
RAM harness with no production service bindings or hardware backend. Frame
limits are qualification checks for this isolated compiler build, not a
production aggregate stack budget or callback latency guarantee.

The existing job was collected successfully: 64 ordered traces / 43,448
operations match the Python plan; native sanitizer and A53/QEMU each pass
6,869 cases. The deliberate assertion exits 99 without a PASS marker. Ten
source hashes and the collected ELF hashes match. Wall time 4.941834 s,
CPU 0.001345241 h, runner cgroup peak 39,927,808 B.

The enabled unity build has a 5,360-byte private owner. `gsv_step` is split:
the entry wrapper is 0 B and `gsv_step.part.0` has a 144-byte static frame.
This was explicitly reviewed because the runner's threshold lookup selects
only the wrapper name. Arm/peek are 0 B; callback, harness and rejected recursive
entry frames remain additional. This is not a production aggregate budget.
Separate compilation and exact-main RAM composition are the next check.
Full artifacts, including disassembly and trace, remain on the local NVMe at
`/srv/codex-hil-nvme/gic-single-view-a53-s10-20261204-v1/artifacts`.

## Separate-unit main-loop composition

S10 job `20261204T151922Z-83c79bec` passed 12 scenarios of 6,000 turns
plus the deliberate missing-hook refusal (exit 99, no PASS). The module was
compiled as a separate unit and linked with the hash-bound copied main objects.
All BSP/lwIP/worker/debug definitions were RAM sentinels. Both fixed views,
maximum Secure geometry, bounded callbacks per turn, service order, periodic
and permanent busy, callback unavailable/errors, completed-result withdrawal,
and disabled module/hook controls were exercised. No real service was run.

The linked module owns 5,360 B aligned to 64 B. Static own frames are step
144 B, arm/peek 0 B, hook 48 B, callback entry 32 B, read 64 B and context
32 B. Compiler part/clone names are included in the qualification ceilings.
These are separate frames, not a production aggregate stack or timing budget.
Disabled module variants have no static data or undefined symbols. The
617 explicit bundle members and four queue inputs were hash-verified after
collection, as were the ELFs. Retained main source and copied main object
bindings remain unchanged. Evidence and full local artifacts are recorded in
`evidence/genesys-master-integration-2026-12-04/master-gic-single-view-composition/report.json`.

The next source review must establish CPU0 mapping, access semantics and
synchronous-abort behavior before a live callback can be considered. Current
RAM qualification does not admit a backend or deployment.
