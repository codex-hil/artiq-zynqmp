# GIC provenance manifest v2

This is a file-only, offline prototype beside the unchanged mock-v1 schema.
`validate-gic-manifest-v2.py INPUT --output RESULT` returns0 for a structurally
valid manifest and2 for rejected input. Neither outcome admits physical state.
The input must be a regular JSON file up to2MiB, without duplicate/unknown keys.

Top-level fields: `schema=gic-provenance-v2`, `kind=synthetic|unverified-file`,
`capture_id`, `board_serial`, `cpu`, `image_sha256`, `canonical_lease`,
`before`, `after`. Identity and lease strings are declarations, not verification.
Each bookend contains Secure then Non-secure bank declarations.

A bank has `view`, `context`, `transport`, `records`. Context contains CPU0,
currentEL/DAIF, `provenance=declared|unknown`, and a nonempty reference.
Unknown context requires null EL/DAIF. Transport has method `mock|unbound`,
CPU-bank `cpu0|unknown`, security-view matching the bank or `unknown`, and a
reference. No real transport is implemented or authorized by this schema.

Every record has address, state, raw32-bit word or null, known_mask32-bit word,
alias_of object or null, and a reason. Raw bits are preserved, not masked away.

| State | Representation | Interpretation |
| --- | --- | --- |
| measured | raw word, full mask, no alias | Caller declares a direct observation; remains unauthenticated |
| unavailable | null raw, zero mask, no alias | No observation; a zero value cannot be substituted |
| filtered | raw word, partial/zero known mask, no alias | Unknown bits remain unknown, including when raw is zero |
| aliased | raw word, full mask, explicit target | Supported only for Secure ABPR -> Non-secure BPR; not independent view evidence |

Non-secure ABPR must be unavailable. Secure ABPR may be aliased or unavailable.
Available data requires declared context and CPU/security transport labels;
these labels are not authenticated. No automatic priority conversion occurs.

If TYPER is available, all geometry-derived record addresses must occur exactly
once, with no extras or forbidden accesses. If TYPER is unavailable, the bank
contains only its unavailable TYPER record: geometry is unknown. A filtered or
aliased TYPER cannot determine geometry. Different known geometries are rejected.

Valid manifests may retain unequal bookends as explicitly unstable evidence.
The report always has `physical_complete=false`, `hardware_admitted=false`,
`runtime_admitted=false`. Equal bookends do not exclude intervening changes.
This format lacks authenticated image/context/transaction provenance and a real
capture/timing envelope; it cannot yet serve as a physical-capture protocol.

Reproduce synthetic checks with:

```sh
python3 diagnostics/drtio/aux_protocol/test-gic-manifest-v2.py \
  --output /srv/codex-hil-nvme/NEW-UNIQUE-TEST-DIRECTORY
```

Next offline work: an explicit synthetic-v1-to-v2 adapter that preserves raw
words, marks unavailable/filtered/alias cases without inventing independent
observations, and refuses promotion of mock metadata into physical evidence.
No runtime or live backend follows automatically from this adapter.
