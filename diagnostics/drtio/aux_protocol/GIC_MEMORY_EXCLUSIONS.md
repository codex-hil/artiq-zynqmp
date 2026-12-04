# Partial memory exclusion inventory — 2026-12-04

Read-only inventory; incomplete and NOT an allocation authority. No hardware
access, build or memory write occurred. Exact ten-file hashes, segment intervals
and separate provenance classes are in `master-gic-memory-exclusions/report.json`.
No `.map` file was found inside the dated debug-services build tree; this is a
bounded search result, not a claim that no map exists elsewhere.

| Exclusive-end interval | Occupant/evidence |
|---|---|
| 0x20000000–0x20000058 | Retained CPU1 bridge PT_LOAD |
| 0x20200000–0x20316b56 | Retained worker32 PT_LOAD, including BSS |
| 0x20316b58–0x20326b60 | Worker BSS-end/stack-top symbols; current linker reserves64KiB stack plus alignment |
| 0x200ff000–0x20100100 | Retained CPU0 mailbox/body source declaration |
| 0x200ff000–0x20100200 | Current restore script zeroing footprint:1152 default32-bit words, not executed here |
| 0x21000000–0x21100000 | Retained CPU0 kernel input buffer declaration |
| 0x22000000–0x22200000 | Current CPU1 DMA source declaration:32x65536 bytes |

CPU0 ELF load intervals are also recorded. Its ELF alone cannot describe CPU1,
fixed-address mailbox/input/DMA accesses or reset/restore writes. CPU1 stack
reservation reaches beyond PT_LOAD; the load extent is not the lifetime extent.
Source declarations are NOT proof of current RAM use or exact retained-worker
build identity. Current Rust/linker input hashes must not be silently promoted
to retained binary bindings. The mailbox body extends across the next4KiB
boundary. A one-page exclusion would be too small even by the retained source.

Retained CPU0 bridge code explicitly flushes input/mailbox and invalidates
mailbox reads. That is a protocol-specific implementation, not evidence that
our future diagnostic slot or DAP path has the same visibility properties.
No existing flush/invalidate is copied or executed by this review.

The current restoration wrapper resets/boots PMU+FSBL, programs PL and loads
both CPU images. It is not a noninterfering readout path and does not preserve
a diagnostic record by default. Reviewing the script does not authorize running
it, stopping CPU1, clearing mailbox or probing RAM.

Still missing: complete PL/DMA master destinations, PMU/FSBL/other CPU lifetime
footprints, exact source-to-worker bindings, full map/linker ownership and fresh
live/restore/visibility evidence. No gap in this partial inventory is available
memory. No diagnostic address or reservation has been selected.

Next safe step: pure interval-overlay reporter that retains evidence classes,
compares candidate footprints against both ELF and declared exclusions, and
refuses allocation approval when the inventory/ownership is incomplete. Test
synthetic boundary and overflow cases on S10; do not recommend a free region.
