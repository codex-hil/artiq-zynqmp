# Default-disabled synthetic C continuation proposal

This module evaluates a fixed RAM packet and returns only unbound target data.
It does not capture an exception, call a handler, modify an exception frame or
banked register, retry a load, store an MMIO result or perform recovery.
All hardware/runtime/physical/recovery/handler fields remain false. Enablement
requires `GFP_ENABLE_RAM_ONLY=1` and a separately enabled RAM decoder.

## Packet and decision

The packet contains code/fault/private-output/caller declarations, a synthetic
event, a separate banked-context declaration, raw bytes and the layout digest.
The code text must match all nine compiled specimen words and exact bounded
entry/load/recovery/end offsets. Code and fault image declarations must agree.
The fixed instruction/TYPER address/syndrome, request, CPU0/view/EL3, private
RAM/caller bounds and audited saved-register guards are checked. The decoder
must return banked data and a known same-stack SP. Exact event/context/image/
PC/FAR/instruction/syndrome/active/non-nested/recoverability matching follows.

On a match, status `GFP_PROPOSAL` supplies a known recovery-label target.
It does not change ELR or install a continuation. Every logical refusal returns
`GFP_DELEGATE` with target zero/unknown and all admission/action flags false.
The whole input packet remains unchanged. Invalid flags/absence or a disabled
decoder cannot produce a proposal. Declaration equality is not authentication;
this remains the same synthetic-only boundary as the Python model.

The caller supplies stable accessible, aligned, disjoint state/input/result
objects and serializes access. The first valid buffer-contract call consumes
the caller-owned zero-initialized state, even on logical refusal. Any later
call returns `GFP_CONSUMED` and clears target/action flags. There is no reset
API, atomic guard, trusted capture or security isolation. New state objects and
memory are under caller control; this convention is not a hardware interlock.

Invalid sizes, null/wrapped pointers, bad typed alignment or overlap are
buffer-contract refusals (`GFP_INVALID`) before a logical attempt. They leave
all objects unchanged, because consuming aliased state could corrupt input.
Always use the current return status, never a cached result. Pointer arithmetic
checks do not establish that an arbitrary pointer is backed by RAM.

## Oracle qualification

The S10 native runner builds a synthetic packet from the compiled load and
audited layout fixtures. It derives Python reference decisions, changes each
bit of the entire C packet and compares every C result/target with that oracle.
It independently checks ctypes/C sizes and field offsets before exchanging
packet bytes. The harness asserts input preservation, consumption/reuse refusal,
zero action flags and preflight alias/size refusal. ASan/UBSan cover enabled,
default, explicit-zero and proposal-enabled/decoder-disabled builds. Default and
zero module text must match. The enabled native proposal module may depend on `gfv_decode` and the
host compiler's verified `__stack_chk_fail` protection helper. Its object must
show the native stack-canary access and failure relocation; no other undefined
helper or internal mutable/static state is allowed. A freestanding target
requires a separate dependency/ABI qualification.

The two fixtures are different unexecuted/layout images, not a unified live
capture. The byte-mutation set includes harmless padding and non-guard bytes;
a returned proposal is still only a matching synthetic declaration. No A53
proposal-layer ABI/frame, actual capture, IRQ/FPU nesting, bus completion,
platform recoverability or real network/worker coexistence is qualified by
these native tests. No deployment follows automatically.

S10 retry `20261204T162520Z-8c532297` collected **5,505 oracle vectors PASS**
under ASan/UBSan: 1,784 unbound targets and 3,721 refusals, with no targets in
all three disabled/dependency-negative modes. The fixed packet is 688 B;
its initial seed plus each packet-bit flip is included. Native C/ctypes layout,
input preservation, reuse refusal and preflight alias/size controls passed.
Eleven input hashes per attempt match. Full vectors/logs/binaries remain in
`/srv/codex-hil-nvme/gic-frame-proposal-s10-20261204-v2/artifacts`; log digests
and counts are committed with qualification evidence.

The first job exited 1 after enabled oracle checks because the dependency
allowlist omitted native GCC's `__stack_chk_fail`. Its logs/accounting/source
are retained. The retry changes the runner only, verifying the native canary
access/failure relocation and keeping stack protection enabled. No proposal,
decoder or harness logic changed. This does not qualify a freestanding runtime.
Next: separate A53 RAM-only proposal/ABI/frame/instruction/oracle qualification,
including both fixed-view positive seeds. No real handler or MMIO execution.
Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-frame-proposal-ram/report.json`.

## A53 qualification candidate

The new A53 runner builds proposal, decoder, harness and Linux-user support as
four separate units. A shared fixture/oracle module uses the same packet schema
and Python predicate as the native qualification, with positive seeds for both
fixed views, every packet-bit flip for each seed and explicit boundary cases.
The binary output stream is compared in full with Python reference decisions
and a terminal count record. It is not a trace of hardware state.

The test support implements only Linux-user read/write/exit calls and bounded
RAM helpers (up to 1,024 B for the 688-byte test packet). Support syscalls are
not part of either product module. Both modules must contain no privileged,
FPU/SIMD or indirect callback instructions and no mutable storage. The proposal
object may reference only the decoder; the complete ELF must be fully resolved.
Default/explicit-zero text equivalence, disabled decoder behavior, deliberate
assertion exit 99, pre/post-run ELF hashes and an explicit packet layout
descriptor are checked. Static frames are recorded per unit including compiler
parts, without claiming a production aggregate stack or timing budget.

Job `20261204T163748Z-0479b8a9` was submitted through the S10 queue. Its result
must be collected before claiming A53 PASS. This does not link a real vector,
replace a handler, capture an exception/banked state, execute the compiled
TYPER-load specimen or access a board.

S10 job `20261204T163748Z-0479b8a9` was collected with **11,018 A53/QEMU oracle
vectors PASS**, both positive-view seeds, 3,568 unbound proposals and 7,450
refusals. Default/zero/decoder-disabled modes return no targets; forced assertion
exits 99 with empty output. Fourteen input hashes and all collected ELF/output
hashes match. Packet/result/state layout is 688/32/4 B. The proposal's own static
frame is 320 B, decoder 0 B, harness main 144 B; support frames are separately
recorded. This does not establish a production aggregate stack or time bound.
The product modules have no mutable data or forbidden instructions, and the
proposal's only unresolved object dependency is the decoder (fully linked in
the test ELF). No native stack-protector runtime assumption was transferred.

The next safe step is a copied, default-disabled synchronous-vector capture
hook ABI, deliberately unbound, so the real saved-SP/banked-context interface
can be inspected without installing a handler or writing ELR/SPSR. Default-off
object equivalence and preservation of the old FPU/handler paths must be checked.
Full packet/output binaries remain on the NVMe artifact root; evidence:
`evidence/genesys-master-integration-2026-12-04/master-gic-frame-proposal-a53/report.json`.
