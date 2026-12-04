# Default-off foreground hook: retained-source copy only

The preparation tool requires the independently supplied retained main SHA256,
checks its unique declaration/call anchors, and copies required headers/source
into a NEW directory. It changes only the copied main.c. A patch and receipt
record exact retained/copied source hashes, object identity and build commands.
The retained application, its ELF/object and current checkout firmware sources
are never edited. This is not a deployment tool.

The inserted conditional declaration/call is guarded by
`GOC_ENABLE_COPY_ONLY_FOREGROUND_HOOK`, undefined by default. It references
`goc_copy_only_foreground_noop()` after `genesys_kernel_poll()` at the reviewed
loop boundary. The symbol deliberately has no definition. No cursor storage,
GIC read, worker flag query, export or runtime backend is introduced.

A small Dell compile used unchanged flags from the retained main compile
database (including O0/SDT); only private input/output/compiler paths were
remapped and stack-usage metadata added. No whole application was linked.

Default-off qualification requires byte-identical .text/.rodata/.data and
raw .rela.text, plus identical canonical relocation target meaning and BSS
size. No path/string normalization is used. Retained/current source hashes
are rechecked. Deliberate instruction corruption must fail equivalence.
The generic earlier IRQ relocation helper encountered non-string rodata here;
the new checker compares full readonly bytes and symbol/section targets rather
than interpreting arbitrary data as strings.

In the enabled unbound object, exactly one new undefined symbol is expected;
last call relocations must be input -> transfer -> workerpoll -> placeholder,
with the placeholder immediately after the worker call. BSS remains unchanged.
Both objects retain main80B/print_ip32B/print_ip_settings48B own frames. These
frames exclude external calls, IRQs and any future hook implementation.

Results do not qualify scheduling, callback timeout, worker quiescence, GIC
bank/security identity or current physical runtime. The enabled unbound object
cannot be used as firmware. Hardware and all retained files remain untouched.

Next safe work: bind the copied placeholder only to a separate RAM-only cursor
sentinel harness under A53 QEMU. Verify per-loop service ordering, busy gating,
reentry and withdrawal while preserving the original default-off equivalence.
Do not link a real MMIO backend or build/deploy a runnable retained application.
