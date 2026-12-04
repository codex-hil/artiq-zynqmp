# Retained A53 synchronous save/restore layout

The abstract saved-state model is not the retained BSP's actual stack layout.
The hash-bound retained ELF saves **176 bytes** for the synchronous integer
path. It has **no ELR/SPSR stack slots**, and the existing C handler dispatch
receives registered data (`NULL`), not a pointer to those saved registers.
This review changes no vector, handler, firmware or hardware state.

## File-bound instruction evidence

`review-gic-vector-frame.py` requires the known retained ELF hash, reads allocated
ELF section bytes and checks all eleven pre-index STP saves and eleven inverse
post-index LDP restores, the BL dispatch target and final ERET. It also checks
the actual C dispatch bytes and initialized table data, and compares the IRQ
banked-state prologue. Three supporting source files are hashed. This is local
read-only file analysis, not a build, CPU execution or S10 regression job.

The linked synchronous prologue at `0x384` pushes these pairs, in order:
X0/X1, X2/X3, …, X18/X19, X29/X30. The integer restore starts at `0x458` in
reverse order and ends in ERET at `0x484`. Offsets below are from SP **after all
eleven pushes**, before the C call at `0x454`:

| Offset | Registers |
| --- | --- |
| 0, 8 | X29, X30 |
| 16, 24 | X18, X19 |
| 32, 40 | X16, X17 |
| 48, 56 | X14, X15 |
| 64, 72 | X12, X13 |
| 80, 88 | X10, X11 |
| 96, 104 | X8, X9 |
| 112, 120 | X6, X7 |
| 128, 136 | X4, X5 |
| 144, 152 | X2, X3 |
| 160, 168 | X0, X1 |

For the modeled same-level/same-stack path the pre-save SP is saved SP plus
176. This is not a universal rule for every exception stack selection. The
full virtual X0–X30 array must not be cast to this area. X20–X28 have no slots;
their preservation requires the actual ABI/path evidence, not invented values.
The virtual model's SIMD/FPU/status/output fields have no slots here either.

## ELR/SPSR and C dispatch ownership

The non-FPU synchronous path does not spill or reload ELR_EL3/SPSR_EL3. They
remain separate banked context for exception return. Its C wrapper at `0x5440`
loads slot 1 of `XExc_VectorTable`, passes that entry's Data in X0 and tail
branches to the handler. The initialized Data is NULL. No saved-SP argument
is passed. Replacing registered Data with an arbitrary pointer would not
establish a current exception-frame capture or an authenticated context.

The unchanged default handler does not return. Editing an invented ELR field
in stack RAM would not redirect the unchanged synchronous return path. The
virtual model's ELR-only copy operation is therefore an abstract requirement,
not an implementation of this BSP's exception handling. It needs an explicit,
reviewed bridge before it can even be considered for real entry/return.

By contrast the IRQ path saves an additional 32 bytes after the same 176-byte
integer area: SPSR at offset 0, padding at 8, CPTR at 16, ELR at 24, all relative
to the IRQ saved SP. Total IRQ integer/banked save is 208 bytes. **These IRQ
offsets do not apply to the synchronous area** (sync offset 24 is X19).
Neither layout number is an aggregate stack bound for nested handlers/services.

## FPU and nesting boundary

The linked synchronous vector has a separate ESR-classified lazy-FPU path.
The BSP source declares a global 528-byte FPU context (Q register storage plus
FPCR/FPSR) and warns that its default size assumes no nested FPU-using interrupt.
That global storage is not part of the 176-byte integer area. This review does
not change FPU trapping, the global context, IRQ behavior, masks or nesting.
A possible integer-only observer bridge still needs full preservation and
nested-exception qualification; prior RAM-model tests do not provide that.

## Safe continuation

The next safe step is a read-only RAM frame-view adapter for the **actual
176-byte layout**, accepting separately supplied banked ELR/SPSR and code
binding. It must expose only present registers, explicitly mark missing data,
validate guard registers from their real slots and return an unbound proposal.
It must leave every input byte unchanged. No writes to banked registers,
handler installation, MMIO or firmware deployment follow from this review.
Actual capture provenance, current image/CPU/security state, platform error
containment, bus completion and service coexistence remain unqualified.

Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-vector-frame-audit/`.
