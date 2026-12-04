# S10 separate-adapter composition — 2026-12-04

This research software-qualification task follows the new S10-first rule.
HP queue task `GRAVIQ-ARTIQ-GENESYS-GIC-COMPOSITION-001`, job
`20261204T141538Z-81119fe8`, used the validated ARM GNU13.2 installation and
S10 QEMU8.2.2. S10 was available with sufficient memory. ARM/QEMU need no
floating FPGA license; no license/VPN configuration was changed.

Only an explicit618-file bundle was synchronized: five isolated adapter/test
sources, two previously qualified main objects, and611 required BSP header
files. Every archive member is regular/path-checked and SHA256-checked before
compiling. No full repository, credentials, other project, board tools or
current firmware image was uploaded. HP policy remained unchanged; the task
was explicitly staged under the existing approved task root with its ARTIQ
project identity and exact file allowlist.

`gic_foreground_adapter_ram_harness.c` replaces direct cursor use with the
separate private adapter API. All BSP/lwIP/worker/debug symbols remain RAM-only
sentinels. The copied main objects are reused byte-for-byte; their earlier
default-off source/object-equivalence gate was rerun on Optiplex. No current or
retained firmware was edited, linked as firmware or deployed.

S10 cases: enabled8, default-off-main2, adapter-off-with-enabled-hook2, plus
missing-hook negative99/noPASS. Each passing case executes1200 final-loop
turns:14400 total. Order, one-callback budget, periodic/permanent worker blocks,
context/first/middle/final read errors, recursion and permanent withdrawal pass.
The adapter-off variant has no BSS/undefined dependency in its module object.
The RAM-only memset helper refuses clearing more than64B per call.

The queue automatically collected artifacts, logs and accounting on HP. Local
NVMe keeps an additional explicitly fetched copy. Result: exit0, wall1.990556s,
CPU1.790611s /0.000497392CPU-h, cgroup peak47808512B (45.59MiB). The systemd
MemoryPeak field was unavailable; the peak above is the remote runner's actual
cgroup memory.peak value. This is a genuine small software-qualification build,
not HDL synthesis, an instrument result or a physical management-latency claim.
No repeated workloads were run to inflate accounting.

Next safe work: consolidate the physical-observation admission checklist from
existing source/evidence: exact current-image/restoration identity, canonical
lease, available CPU/security view and remaining unknowns. Do not silently
promote this completed RAM qualification into live GIC access or deployment.
