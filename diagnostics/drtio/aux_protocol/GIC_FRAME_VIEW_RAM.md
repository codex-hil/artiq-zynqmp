# Default-disabled C RAM frame decoder

`gic_frame_view_ram.c` implements only read-only decoding/availability for the
176-byte synthetic sync area. It is not the continuation classifier, live stack
capture or an exception handler. The module is disabled unless
`GFV_ENABLE_RAM_ONLY=1`. It has no internal mutable/static result buffer.

## API and availability

The caller supplies stable accessible RAM, aligned typed result/context objects,
an exact 176-byte raw extent (byte alignment is sufficient), saved-SP declaration,
optional separately supplied banked context and a 32-byte layout-ELF digest.
The digest identifies the audited layout file, not the current loaded image.
Pointer extent arithmetic and metadata are checked before input reads; no
software check establishes that an arbitrary pointer actually refers to RAM.
The caller must provide accessible stable objects and serialize access.

Only 22 actual saved words are exposed, in stack-slot order. There are no
storage entries for X20–X28. `gfv_slot_for_register` reports these registers
absent and leaves the caller's slot variable unchanged. It does not substitute
zero as a register value. The optional ELR/SPSR fields and interrupted SP have
explicit known flags; their zero storage when unknown is not a measured value.
With no banked context, status is `GFV_INTEGER_ONLY`. With a valid synthetic
context it is `GFV_WITH_BANKED`, even if the same-stack/mode declaration is
insufficient to make interrupted SP known. Neither status admits recovery.

The decoder checks layout identity, saved-SP alignment/overflow, context size,
CPU/view/handler/synthetic/same-stack metadata and output/input overlap. It
never changes raw input, context or layout digest. Every refusal and disabled
return leaves the output object unchanged. Therefore callers **must check the
current returned status**; a previous successful result is not fresh readiness.
Output writes are not an atomic publication to another CPU or exception level.
A real fault on inaccessible input/output RAM is not caught by this decoder.

## Qualification

Native S10 controls compile the module separately, with ASan/UBSan for the
linked tests. They exercise all 16 raw-buffer alignments, each bit of all 176
bytes, the independent audited register-slot fixture, truncated/extended/IRQ
lengths, output/context/hash lengths, null/wrapped pointers in rejected shapes,
metadata failures, context absence, output overlap, and input/output preservation.
A valid input ends exactly at a protected page to detect reads beyond byte 176.
Default and explicit-zero modes must not access their deliberately invalid
inputs, have identical text, and have no module BSS or undefined symbols.

No A53 frame/ABI/stack, real capture, finite bus time, exception return,
identity/security proof, MMIO or service coexistence is qualified by native
RAM tests. The C module does not write banked registers, install vectors,
link retained firmware or run the compile-only load specimen.

S10 job `20261204T160139Z-e8d31e4b` was collected with exit 0: **2,278 enabled native controls PASS**, plus default and explicit-zero no-access runs. Five input hashes match; disabled text equivalence/no-BSS/no-undefined checks passed. Wall 1.036660 s, CPU 0.000287435 h, cgroup peak 30982144 B. Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-frame-view-ram/report.json`. Next: isolated A53 RAM harness/ABI/frame/instruction qualification on S10; no load-specimen execution, real capture, handler or MMIO.
