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
