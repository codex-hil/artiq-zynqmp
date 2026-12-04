# SPDX-License-Identifier: LGPL-3.0-or-later
"""Immutable serialized RAM lifecycle only; no concurrency or hardware proof."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Slot:
    state: str = 'EMPTY'
    payload: bytes | None = None
    owner: int | None = None
@dataclass(frozen=True)
class Result:
    slot: Slot
    output: bytes
    status: str

def step(slot: Slot, operation: str, output: bytes, *, owner: int = 1,
         payload: bytes = b'', contract_ok: bool = True) -> Result:
    """Owner number/status are model declarations, not authenticated handles.

    finish models an already successful constructor copy. It is not a capture.
    Caller must serialize and inspect this invocation's returned status.
    """
    if not contract_ok:
        return Result(slot, output, 'INVALID')
    if slot.state not in ('EMPTY', 'WRITING', 'READY', 'TAKEN', 'FAILED'):
        return Result(slot, output, 'INVALID')
    if operation == 'begin' and slot.state == 'EMPTY' and owner > 0:
        return Result(Slot('WRITING', None, owner), output, 'BEGUN')
    if operation in ('finish', 'fail') and slot.state == 'WRITING' and owner == slot.owner:
        if operation == 'fail' or type(payload) is not bytes or len(payload) != 328:
            return Result(Slot('FAILED'), output, 'CAPTURE_FAILED')
        return Result(Slot('READY', payload), output, 'PUBLISHED_UNVERIFIED')
    if operation == 'take' and slot.state == 'READY':
        # Only valid immutable raw payloads are publishable by this abstract model.
        if type(slot.payload) is not bytes or len(slot.payload) != 328:
            return Result(slot, output, 'INVALID')
        return Result(Slot('TAKEN', slot.payload), bytes(slot.payload), 'TAKEN_UNVERIFIED')
    if operation == 'take_disabled':
        return Result(slot, output, 'DISABLED')
    return Result(slot, output, 'REFUSED')
