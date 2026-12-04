# GIC diagnostic integration readiness — 2026-12-04

Decision: RAM chain qualified; live integration and recovery NOT ADMITTED.
This is a read-only evidence review, no new compute job or hardware access.
Source report hashes are in `master-gic-integration-readiness/report.json`.

| Area | Established | Remaining requirement |
|---|---|---|
| Private dataflow | 384 synthetic A53 iterations, four rejected mutants; frame and record poisoning | Actual exception capture provenance |
| Consumer | 4243 native and A53 controls, ABI280B, default-off | Production publication/storage ownership |
| Vector copy | Original/default/zero object identity; enabled48B wrapper compiled only | Hook intentionally undefined, no installation |
| Context | Raw words copied unchanged; unknown fields stay unknown | Current image, CPU, transaction security view and request provenance |
| Containment | Retained sync/SError handlers self-loop | Platform-qualified abort, SError and stalled-load behavior |
| Runtime | Individual component frames measured | Complete stack/nesting/FPU/IRQ/network/worker coexistence |
| Restoration | Historical retained files and dated receipts | Fresh restore admission bound to actual trial inputs |
| Physical link | Role plan identifies Genesys master/KASLI04 satellite | Actual direct DRTIO cable/ports remain unconfirmed in plan |

The 176-byte sync save area has no ELR/SPSR slots; changing invented RAM
slots cannot redirect exception return. X20–X28 are not captured there. The
owned record omits original SP. CurrentEL and MPIDR scalar values do not
establish security-bank/CPU provenance. Zero known/action flags are diagnostic
semantics, not authentication. QEMU Linux-user has not executed real EL3 reads,
handler dispatch, exception return or a device transaction.

The retained default non-FPU synchronous handler is nonreturning. A copy-only
wrapper that chains to it cannot deliver a foreground C error return. Capturing
a record therefore also needs a qualified retrieval path after that nonreturning
handler; an ordinary foreground polling reader is not sufficient. A callback
count limit cannot bound a stalled device load. No fault injection, real GIC
load, handler change or physical role-reversal trial follows from these PASSes.

Next safe offline work is a specification for caller-owned single-slot
publication: exact ownership, initialization, single-use/no rearm, nested-entry
refusal, fresh-status semantics and retrieval after prior-path nonreturn.
Separate any RAM lifecycle model from actual exception and security guarantees.
Keep the production hook undefined. Before eventual hardware work resolve the
fresh live/restore/containment gates and confirm physical cabling with the owner;
acquire the canonical device leases for every transport and reset operation.
