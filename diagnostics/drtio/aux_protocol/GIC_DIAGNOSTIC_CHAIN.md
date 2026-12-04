# Private synthetic diagnostic chain — preparation

S10 job `20261204T204019Z-02d4326c` is queued; no execution/PASS claim.
Ten explicit input hashes and both retained-copy bindings were verified.
The product constructor and diagnostic decoder remain unchanged, default-off.

The private A53 test calls the separately compiled record constructor and then
the diagnostic consumer during the fake-frame lifetime. It checks the original
prior path exactly once, unchanged SP/register sentinels, and raw frame before
poisoning. After the frame returns, the test verifies the owned record and
independent diagnostic output, overwrites the intermediate record, and checks
the diagnostic output again. This must not invent SP/banked/admission knowledge.

Six modes each plan 64 iterations: enabled, default-disabled, explicit zero,
constructor refusal, alternating fresh/refused record, and consumer-off with
constructor enabled. Diagnostic output snapshots are checked unchanged when
not ready; stale constructor/consumer bytes are never published as fresh.
Four negative controls corrupt record bytes, corrupt diagnostic slots, skip
fake-frame poisoning, or force an assertion. Expected exit is 99 with empty
output for negatives; this expectation is not yet a result.

The runner retains the previous bound wrapper48B/prior-path/literal substitution
checks, symbol whitelist and no-FP/privileged-instruction checks. Seven MRS reads
are replaced only in the private test. Generated stack frame accounting remains
per unit, never a production aggregate. No actual EL3 capture, exception return,
production hook definition, MMIO, hardware or firmware deployment is performed.
