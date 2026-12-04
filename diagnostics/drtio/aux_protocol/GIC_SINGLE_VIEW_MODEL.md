# Synthetic single-view trace model

`gic_single_view_model.py` builds immutable tuples of context/read descriptions.
It has no callback executor or device backend. A plan selects one known view
and validates uint32 TYPER. Both bookends use only that same view; the other
view causes no operation. Non-secure ABPR is excluded before dispatch planning;
Secure ABPR is labeled an alias. Each payload address occurs once except
TYPER, which has explicitly different geometry-begin/end trace roles.

Each bookend starts/ends with context descriptions. Generic maximum is645
payload words plus one TYPER recheck:1292 register and4 context descriptions
over both bookends. This is not a hardware capacity or access-time claim.
The model does not implement incremental clearing or foreground scheduling;
those are separate requirements from the cursor qualification.

The comparator accepts synthetic v2 manifests only and checks an independently
supplied expected image declaration. It requires the other bank to contain only
unavailable null TYPER and unknown CPU/security/context declarations. It cannot
fabricate another bank by copying a selected Secure alias or zero raw words.

Payload equality includes selected view, CPU/EL/DAIF/provenance category,
transport method/bank/view, address/state/raw/known-mask/alias target. Record
reason and provenance-reference strings are preserved in input but excluded
from that equality. Different labels alone therefore do not imply changed
hardware. Ending contexts and TYPER recheck declarations are required for mock
stability; absent controls return INCOMPLETE, changed controls report unstable.
A malformed or invented bank declaration is rejected by schema checks.

MOCK_STABLE_PAYLOAD never authenticates identity, sampling time, bank selection
or physical state. Every result keeps hardware/runtime admission and physical
completeness false. Equal samples do not exclude intervening changes. No real
clock/context/IRQ/MMU/security access is performed.

S10 tests cover all32 capacity geometries in both selected views, independent
address arithmetic, omitted Non-secure ABPR, four context boundaries, every
available raw-word mutation, differing references/reasons, missing/changed
ending controls, unknown view, image mismatch and attempted physical-file
promotion. These are research software qualification tests, not device results.

Next safe work: prototype a RAM-only executor for this immutable plan with one
operation per foreground turn, explicit ending-context/geometry checks and
unavailable other view. Keep it separate from the qualified two-view adapter;
no live backend, source deployment or hardware action is implied.
