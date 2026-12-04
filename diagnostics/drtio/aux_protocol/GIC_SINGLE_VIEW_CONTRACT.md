# CPU0 single-view observation contract — draft, 2026-12-04

Status: SOURCE-BOUND CONTRACT ONLY; NOT IMPLEMENTED OR HARDWARE-ADMITTED.
No code in this document is a live-access recipe. Existing RAM qualification
remains unchanged. The current two-view adapter must not be used by merely
failing/skipping its second callback and then treating staging as a full dump.

## Immutable scope

One CPU0 foreground owner selects exactly one transaction-security view before
arming: Secure OR Non-secure. Unknown view/CPU-bank provenance is a refusal,
not a reason to probe both. CurrentEL alone is not accepted as proof of the
transaction attributes. There is no operation for selecting another CPU,
changing SCR/security/MMU/IRQ state, halting, acknowledging interrupts, writing
registers or performing recovery. No real callback/backend is implemented.

The selected view is fixed for the entire single-use sequence. No reset/rearm,
implicit retry, automatic alternate-view fallback, stale completion or callback
rebinding is allowed. The other view remains unavailable: null TYPER, unknown
geometry and no invented context/raw words. An alias read in the selected
Secure view is not an independent Non-secure sample.

## Future state sequence

For each of two independently executed bookends:

1. Validate source/image/board/lease/transport evidence under the existing
   qualified window contract. Caller strings alone do not authenticate these.
2. Clear private staging incrementally, at most64B per eligible foreground
   turn. Network and worker polling must occur independently before optional
   observer work. One turn performs clear work OR one callback, never both.
3. Obtain beginning CPU0 context (EL/DAIF and observation sequence/time) in one
   bounded context callback. Record the selected transaction-view evidence
   separately; do not derive it solely from a label or EL number.
4. Read common TYPER once, then derive the capacity-bounded address plan. Do
   not equate capacity with physically implemented/enabled interrupt count.
5. Read each allowed word at most once in this payload. Non-secure ABPR is
   omitted before dispatch and represented unavailable; Secure ABPR is an
   explicit alias. Never dispatch acknowledge/EOI/deactivate/extra addresses.
6. Re-read TYPER as a separately tagged geometry check, not a second payload
   record. Mismatch refuses the sample. This trace may repeat that address;
   the manifest's payload-address keys must remain unique.
7. Obtain ending context in another bounded callback. Changed CPU/EL/DAIF,
   unknown bank/view provenance, any read error or unavailable selected context
   refuses publication immediately, with no retry/other-view read. Matching
   bookends do not exclude intervening changes or IRQ entry effects.
8. Once both bookends finish, compare raw payload and relevant context fields.
   Compare references/timestamps separately: different provenance labels must
   not masquerade as changed register values. Preserve unequal samples as
   unstable evidence without making them publishable as a stable observation.

A generic capacity ceiling gives at most645 payload words per selected view,
plus one tagged TYPER recheck: at most1292 register callbacks and four context
callbacks for both bookends. Non-secure omits ABPR, lowering its bound by two.
These are specification ceilings, not measured hardware capacity, access-time
bounds or a completed ABI/storage design.

## Data and failure semantics

Keep raw32-bit words. Unknown/filtered bits stay unknown even when raw is zero.
No cross-view priority conversion, alias substitution or inferred Group0 absence
is permitted. v2 can carry a selected bank plus explicit unavailable other bank,
but lacks an authenticated acquisition/timing envelope. That envelope needs its
own version and binding; it cannot be smuggled into unknown v2 fields.

The existing v2 `bookends_equal` compares the whole declaration, including
references/reasons. It is not the semantic payload-stability predicate needed
above. Do not promote it to a physical coherence check. Preserve source evidence
and test the future semantic comparison explicitly before changing any format.

Single-use completion is a scoped, unverified observation only. Readiness is
withdrawn on a relevant worker/fault event and does not automatically rearm.
A fresh accessor is required before use; cached pointers cannot be revoked
retroactively. Active-recursion checks do not supply IRQ/thread synchronization.
Callback deadlines and bus-hang containment must be evidenced before any live
binding. A read-count ceiling does not recover an AXI/DAP stall.

## Gaps against qualified RAM implementation

| Existing item | Required change, still offline |
| --- | --- |
| `gic_observer_cursor_mock.h` automatically moves view0 -> view1 | Explicit immutable selected-view plan, no callback to the other view |
| Shared CPU offset list always includes ABPR | Skip Non-secure ABPR before callback; preserve alias classification for Secure |
| One context callback at bank start | Beginning/ending context and separate geometry recheck trace |
| Adapter exposes whole synthetic result | Explicit selected-view/incomplete-other-view envelope; no promotion of staging |
| v2 whole-object equality | Separate payload/context stability from provenance/time difference |
| RAM timing, supplied identity strings | Actual identity/view/timeout/service coexistence gates remain open |

Next safe work: implement and test only the address/trace planner and semantic
payload comparison for synthetic single-view fixtures. No MMIO callback, device
transport, firmware binding, current-image claim or hardware operation follows.
