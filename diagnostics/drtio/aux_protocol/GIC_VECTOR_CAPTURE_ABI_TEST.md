# Private synthetic A53 capture-wrapper ABI test

This test never executes the production wrapper. It extracts the hash-bound
copy's 48-byte wrapper shape, renames every entry/capture/prior symbol to private
`gct_` names, and replaces exactly seven privileged MRS reads with literal RAM
loads. The production hook has no definition and is not linked into any test ELF.
The real copied source/object remain unchanged and continue to be unbound.

The baseline object retains the original prologue/SP relation, capture call,
epilogue and prior tail branch instruction words. Seven literal-load register
destinations and 56 bytes of synthetic values are checked. Test ELFs must contain
no `gfc_` symbol, undefined helper, FPU/SIMD or privileged read/write/return
instruction. Linux SVC appears only for test output/exit. This does not test
actual EL3 register access, exception entry/return or hardware state.

## Executed RAM contract

The test caller preserves its C caller's X19–X30 in 96 bytes and allocates an
additional 176-byte patterned area. This is a **fake area**, not the retained
vector's actual saved register content. It fills all 22 words with varied
64-bit seed patterns, establishes X19–X29 sentinels, and calls the private wrapper.
The private receiver verifies the original saved-SP relation and all eight raw
arguments, including values larger than 32 bits. It also checks the wrapper's
saved X29/X30 immediately below the area, including the exact return label.
The private prior path must run once after capture and see unchanged data.
After return, SP, X19–X29 and all 22 fake words must match. The outer caller
then restores the original C caller's registers. Sixty-four seeds are exercised.

Five negative variants must exit 99 with empty output: wrong saved-SP offset,
wrong raw argument, bypassed prior dispatch, clobbered X19 and forced assertion.
These demonstrate detection of the relevant ABI failures; they are not real
CPU exception injection or hardware recovery tests.

The wrapper's own 16 B and test receiver's own 16 B are separate from the
exercise's 272 B (96+176). Compiler own frames are recorded separately. No
production aggregate stack, latency, nested-FPU/IRQ, atomic capture lifetime or
bus completion bound is established by this synthetic test.

## Next boundary

The next safe step is an isolated default-disabled RAM capture-record builder:
copy the borrowed 176 bytes within the call lifetime, preserve the seven raw
register declarations, and mark image/security/request/provenance unknown.
It must not retain a borrowed stack pointer or turn data into admitted recovery.
No production hook implementation, banked-register write, handler installation,
MMIO or firmware deployment follows automatically.

S10 job `20261204T170305Z-914f57d7` collected PASS64 seeds and all five negative controls. Six input hashes, both production bindings and all generated ELF hashes match. C own frames: validator96 B, prior48 B, main64 B. Wall 0.965283 s, CPU 0.000270484 h, cgroup peak 22933504 B. Evidence: `evidence/genesys-master-integration-2026-12-04/master-gic-vector-capture-abi/report.json`.
