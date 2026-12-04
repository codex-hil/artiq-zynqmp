# Single-use diagnostic publication contract — 2026-12-04

Status: offline specification only. No slot implementation, atomics, cache
maintenance, production hook or live retrieval backend is supplied.
The constructor, consumer and private synthetic chain remain unchanged.

## Ownership and extent

An explicit caller owns one aligned, stable accessible RAM allocation for its
entire diagnostic session. It contains lifecycle metadata and an owned record;
no borrowed frame/context pointers are retained. The session identifier is an
opaque caller declaration, not board/image authentication. Do not copy it into
`gcr_record.request_id` or set record provenance/admission flags.
Before exposure to a producer, the owner initializes state and makes payload
unavailable. The producer may use the allocation once. The receiver obtains an
independent diagnostic output by copying through the qualified consumer.
No receiver may inspect incomplete payload or infer freshness from old output.
No allocator, destructor, I/O, network service or arbitrary callback is invoked
from capture. The actual storage/linker placement remains unspecified.

## Abstract serialized state machine

| State | Meaning | Permitted operation and next state |
|---|---|---|
| EMPTY | Owner-created, unavailable payload | First valid begin consumes slot -> WRITING |
| WRITING | One producer owns in-progress payload | Successful copy -> READY; constructor refusal -> FAILED |
| READY | Complete unverified record; immutable | Successful diagnostic read -> TAKEN; failed read leaves READY |
| TAKEN | Single successful retrieval already consumed | Refuse all begin/read operations |
| FAILED | First capture attempt failed after valid begin | Refuse all begin/read operations |

There is no clear, reset, retry, rearm or release-to-EMPTY operation. Owner
initialization is a pre-exposure allocation contract, not an API to reuse an
active slot. Reinitializing externally does not preserve single-use semantics.
A separate new session may be considered only outside this lifecycle and must
not be claimed to authenticate physical acquisition.

Validate the complete buffer contract before any state read or write: sizes,
alignment, non-null extents, overflow and all input/output/state aliasing.
Contract failures leave every object untouched. A valid begin from EMPTY
consumes the slot even if later copy fails. Begin from any other state refuses
without modifying payload/state. Nested or repeated begin while WRITING does
not publish, overwrite, mark FAILED or cancel the outer producer. Only the
original abstract owner may finish. Malformed/unknown state values refuse and
remain unchanged. No external API may set READY directly.

READY is published only after a successful current `GCR_COPIED_UNVERIFIED`
result, never on a stale status or old bytes. A diagnostic take first requires
READY; constructor status is supplied internally from this transition rather
than an arbitrary read-call argument. Only a successful current
`GRD_DIAGNOSTIC_ONLY` result consumes READY -> TAKEN. On invalid destination,
unsupported metadata or disabled consumer, output remains unchanged and slot
remains READY; this is a refused retrieval, not a second capture attempt.
Caller must inspect this take's return status before publication. TAKEN means
only one abstract successful copy, not that a remote observer received it.

## Concurrency and exception boundaries

These are serialized logical rules. Ordinary C/volatile flags cannot implement
interrupt-safe ownership, multicore exclusion or cache-coherent publication.
A lifecycle model may test reentrant operation sequences but cannot establish
that a real nested fault returns, preserves the outer producer or avoids the
BSP global lazy-FPU area. Do not insert lock-taking, IRQ masking, atomic helper
calls, cache maintenance or barriers into a handler by inference from this
specification. Any production concurrency design needs a separate exact
execution-context, compiler, memory-order and memory-visibility proof.

## Retrieval after the prior handler does not return

The retained default non-FPU synchronous handler self-loops. A foreground
reader on that CPU cannot be assumed to run after capture. A synthetic host
reader proves only RAM dataflow; READY does not establish a physical channel.

External debug/DAP readout is a possible future candidate, NOT selected or
qualified here. It needs actual board identity and canonical leases, a known
address from the exact linked image, a bounded safe transaction path, and
proof that the completed bytes are visible through that path. Unflushed dirty
cache lines, debugger halts or stale memory cannot silently count as retrieval.
Do not add a cache flush or halt on this specification's authority.

Another CPU/interrupt/service is likewise unqualified: demonstrate actual
execution, noninterference, coherency and ownership before relying on it.
No network/worker liveness is inferred from historical normal runtime tests.
Reset, power loss or a restoration load invalidates the slot and its address
unless separate retention/placement evidence exists. Extracting a pre-reset
record after resetting is not an allowed assumption. Capture does not authorize
recovering, changing ELR, acknowledging an interrupt or returning from abort.

## Next safe qualification

Build a pure immutable RAM model of these transitions. Check all state/operation
pairs, first failure consumption, nested/repeated begin, stale output handling,
refused take preservation, successful take once, malformed state, disabled
consumer and independence after source/record poisoning. Bind it to these
rules with a separate oracle on S10, including negative controls. Record actual
compute/accounting and research activity fields. This model remains separate
from the real production hook and unqualified post-fault retrieval backend.
