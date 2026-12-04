# Private wrapper and owned record composition

S10 job `20261204T173257Z-a6062fef` completed with workload exit 0.
Five modes each passed 64 seeds: enabled, default-disabled, explicit zero,
refused length, and alternating fresh copy/refusal. This exercises 96 fresh
copies and 224 non-publications. Refusals preserve the previous bytes without
marking a stale record ready. Three negative controls (corrupt owned bytes,
skip fake-frame poisoning, forced assertion) exit 99 with empty output.

The private wrapper substitutes seven privileged reads with RAM constants.
The separately compiled constructor copies the borrowed 176-byte frame and
56-byte context into its own 328-byte record. Context is overwritten, the fake
frame is poisoned after prior-path/register checks, and owned bytes are checked
again after the caller returns. No borrowed frame is read after return.
The prior test path runs exactly once in every positive iteration.

Eight submitted inputs and eight collected ELF hashes were verified. Full logs,
disassembly, objects and generated assembly remain at the path and hashes in
`collection.json`; queue accounting is in `result.json`. Wall time 2.623114 s,
CPU 0.0007311164 hours; largest process RSS 34240 KiB. Individual stack frames
are reported separately; they do not establish production stack headroom.

This is Linux-user A53 QEMU evidence, not EL3 capture, exception recovery,
bus timeout containment or physical proof. Production hook remains undefined;
no installed firmware, handler, MMIO or hardware changed. Identity, security
view, request and admission/action flags remain unknown/false.

Next safe work: specify a read-only consumer contract that rejects admission
or recovery from this unverified record; retain default-off production paths.
