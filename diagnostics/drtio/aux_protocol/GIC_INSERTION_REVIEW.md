# CPU0 observer insertion-point review — 2026-12-04

Status: source-only candidate; NOT integrated, built into runtime or deployed.

The retained source is `debug-services-2026-10-09/amd`, separately hashed in
`master-gic-insertion/report.json`. Its files do not establish the running
board image. Current checkout `management_lwip.c` and `kernel_lwip.c` differ
from that retained build; `debug_lwip.c` matches. In particular, current kernel
source adds state reporting and changes RPC parsing. No current source is
silently substituted into the retained runtime.

## Candidate location

In retained `app/src/main.c`, the final foreground loop calls fast/slow TCP
timers, `xemacif_input`, `transfer_data`, then `genesys_kernel_poll` (line262).
A future optional observer step belongs after these calls, before the next
iteration. DHCP acquisition is an earlier loop; no observer belongs there.
This ordering is a source inventory, not management-latency qualification.

Management TCP receive/ACK/poll callbacks execute protocol parsing and flush
responses. Debug callbacks may read/write RTIO selectors. Kernel polling
processes CPU1 mailbox events, responses and timeouts. Timer callback also
services DHCP/ACD/link work. None is an appropriate place for a synchronous
observer dump, network export, JSON encoding or extra Rust ABI call.

## Required scheduling contract

- Default-disabled build must emit no observer calls/code/BSS. No retained
  source is edited during this review; the existing mock macro is not a
  production integration switch.
- Build the observer as an isolated foreground cursor first. At most one
  explicit context or register callback per eligible loop turn. Clear staging
  storage in bounded pieces rather than memset5224bytes on every turn.
- Preserve unconditional existing network and kernel polling. A positive
  `genesys_kernel_running()` (busy/dead/recovering) skips optional observer
  work only. This gate alone proves neither worker quiescence nor GIC safety.
- Keep result/cursor storage private and static, with one active foreground
  owner. Reject reentry and repeat arming. On error, revoke valid immediately;
  partial staging bytes are private and cannot be published. Any deferred
  clearing must not resurrect stale readiness.
- A context callback is one observation, not an IRQ-entry certificate. Do not
  switch security, CPU state or interrupt masks to fill missing views. Keep
  missing/filtered/alias distinctions in future exports.
- The current `gmo_observe` is synchronous (up to1290 register callbacks).
  Its passing QEMU tests do not make it an eligible loop hook. A count bound
  cannot bound a stalled callback, AXI transaction or elapsed sample time.
- No callback may invoke lwIP, RTIO/mailbox operations, reset/recovery, UART
  dumping or another observer step. Do not expose arbitrary memory reads on
  standard management/debug ports.

## Remaining gates and next step

No observer scheduling, current-image/transport/security provenance, actual
interrupt nesting/FPU stack, physical management latency or recovery has been
qualified. The 496B earlier figure belongs only to its linked mock test.

Next safe work: implement an isolated default-disabled RAM-only cursor and
exercise interleaving with management/worker sentinels. Check callback and
clear-work budgets per turn, busy/reentry/error behavior and stale-publication
refusal. This is separate from changing retained firmware or binding live MMIO.

The report generator records lexical anchors and source hashes; it does not
parse C control flow or prove that callbacks execute in a particular context.
