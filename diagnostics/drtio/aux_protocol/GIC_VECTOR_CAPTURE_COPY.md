# Copy-only default-disabled synchronous capture ABI

This work creates new copies only. The retained BSP source/object and firmware
are unchanged; no generated vector, wrapper or ELF is executed. The capture
hook has no production definition and the enabled object cannot link with the
historical dependencies alone. No handler or recovery path is installed.

## Layout-preserving interposition

The copied source has one conditional CALL26 target change on the non-FPU
`synchronoushandler` path: original `SynchronousInterrupt` becomes
`gfc_copy_capture_wrapper`. The wrapper occupies its own 48-byte executable
section. The `.vectors` section, including FPU state storage/literals, remains
byte-identical even when enabled. Every original vector relocation retains its
identity/addend except that one call target. FPU/IRQ/FIQ/SError and restore
symbol locations therefore remain unchanged. The lazy-FPU path is not routed
through the new wrapper.

The wrapper pushes X29/X30 (16 B), passes the original saved SP as X0, reads
seven raw registers into X1–X7, calls an unresolved hook, restores X29/X30 and
tail-branches to the original C dispatch. Arguments are:

| Argument | Meaning |
| --- | --- |
| X0 | original 176-byte integer save area (`wrapper SP + 16`) |
| X1 | raw ELR_EL3 |
| X2 | raw SPSR_EL3 |
| X3 | raw ESR_EL3 |
| X4 | raw FAR_EL3; validity requires syndrome interpretation |
| X5 | raw MPIDR_EL1; no CPU identity normalization/authentication |
| X6 | raw CurrentEL encoding; not a normalized EL integer |
| X7 | handler DAIF after exception entry; not interrupted DAIF |

Interrupted masks/status belong to the separate SPSR declaration. The wrapper
does not read SCR, select a security view or authenticate a loaded image/request.
It performs no ELR/SPSR/DAIF/SCR/MMU/GIC write. Enabled assembly requires EL3;
a wrong-EL build is refused. The integer-only unresolved callee would still
require ABI, capture lifetime/atomicity, nesting and no-FPU qualification.
The header declares only this unbound eight-argument hook when explicitly
enabled; it exposes no general C entry to the wrapper.

The prior C handler still receives its registered Data (NULL in the retained
file), and its default behavior remains nonreturning. This interposition does
not recover a fault or apply the C proposal layer's target. The wrapper's own
16 B does not include its future callee, vector, IRQ/FPU nesting or establish a
production aggregate stack/time bound.

## Source/object evidence

The generator gates retained source/object hashes and writes a new directory.
It retains upstream MIT notices; the capture additions/header are MIT and the
generator/audit scripts LGPL-3.0-or-later. The bundle contains only two source
copies, the retained object, specs, the six explicit include copies and the
retained command record. The original parent compile recipe is reproduced on
validated S10 ARM GNU13.2, with path remapping only and no debug/optimization
changes. It is not replaced with the different generated BSP command record.

The runner requires fresh original, default-off copy and explicit-zero objects
to match the retained object **in full bytes**, without normalization. Enabled
vectors must match original bytes and canonical relocation targets, with only
the declared call change. It checks all 12 wrapper instruction words and both
relocations, prior path/data symbol locations, no write/system-return/trap
instructions in the wrapper, header visibility and wrong-EL refusal.

Test-only historical link sentinels allow a default inspection ELF to resolve;
they are never executed. The enabled link must fail specifically on the missing
capture hook. No test stub implements that production hook. This is object/ABI
qualification, not actual privileged-register reads or exception return.

Next: a separately named RAM-only ABI harness using test substitutions for
privileged reads, while retaining the real wrapper object and production hook
unbound. Such a harness may check stack/argument/prior-chain preservation but
must not claim to qualify real EL3 reads, captured provenance or recovery.
