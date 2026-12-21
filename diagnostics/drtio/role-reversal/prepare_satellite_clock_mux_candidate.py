# SPDX-License-Identifier: LGPL-3.0-or-later
"""Prepare one primitive substitution in a bound generated Verilog copy only."""
import hashlib


def prepare(source, expected_sha256):
    digest = hashlib.sha256(source).hexdigest()
    if digest != expected_sha256:
        raise ValueError('Original generated Verilog hash mismatch')
    old = b'BUFGMUX BUFGMUX('
    new = b'BUFGMUX_CTRL BUFGMUX('
    if source.count(old) != 1 or new in source:
        raise ValueError('Expected exactly one original SiPhaser clock mux')
    candidate = source.replace(old, new, 1)
    assert candidate.replace(new, old, 1) == source
    return candidate, {'status': 'CLOCK_MUX_CTRL_COPY_PREPARED_NOT_QUALIFIED',
                       'source_sha256': digest,
                       'candidate_sha256': hashlib.sha256(candidate).hexdigest(),
                       'change': 'BUFGMUX -> BUFGMUX_CTRL; instance name and all port wiring unchanged',
                       'reference': 'https://docs.amd.com/r/2025.2-English/ug953-vivado-7series-libraries/BUFGMUX_CTRL',
                       'deployment': False, 'hardware_access': False,
                       'scope': 'Candidate requires tool mapping, clock switching and full fixture validation; no CDC waiver or phase qualification.'}
