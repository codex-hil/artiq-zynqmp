# Default-off owned record diagnostic decoder

Implementation prepared; qualification pending on the HP/S10 queue.
The current report records the explicit six-file source allowlist and hashes.
Submission is waiting for the controller lock; no job ID or PASS is claimed.
Do not duplicate the existing submission.

`grd_decode` requires `GRD_ENABLE_RAM_ONLY=1`. Default and explicit zero
return DISABLED without touching supplied buffers. Enabled mode checks sizes,
alignment, extents, overlap, current constructor status and supported metadata
before writing. It decodes 22 little-endian integer slots and copies raw context
into an explicitly unverified field. Saved/interrupted SP values and known flags,
banked-known and all admission/action flags are zero. No target field exists.
Unsupported nonzero provenance metadata is rejected. This is diagnostic data,
not capture authentication or permission to recover.

Current status alone cannot establish freshness; integration needs a fresh
per-invocation ready flag and publication discipline. Disabled/refused calls
preserve old output, which must not be published as a new result. Buffers must
be accessible stable serialized caller RAM; integer pointer checks cannot prove
accessibility or atomicity. No MMIO/callback, live address dereference, handler,
production hook or exception-return operation is added.

Prepared native ASan/UBSan tests cover both source kinds/all saved-slot bit flips,
metadata bit flips, invalid current statuses, lengths, overlap, alignment,
short inaccessible input and output preservation; default/zero and a deliberately
failing assertion are separate modes. They have not yet produced a result.
After native qualification, broaden relevant lifetime/stale/guard controls and
qualify the separate unit ABI/instructions on A53 before considering integration.
