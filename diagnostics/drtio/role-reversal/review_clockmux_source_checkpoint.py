# SPDX-License-Identifier: LGPL-3.0-or-later
"""Independent data-only review of the read-only new-source checkpoint audit."""
import hashlib
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def review(collection, inputs):
    collection, inputs = Path(collection), Path(inputs)
    job = json.loads((collection / 'job.json').read_text())
    assert job['state'] == 'completed', job['state']
    assert job['result']['exit_code'] == 0, job['result']
    for name, digest in job['spec']['inputs'].items():
        assert sha(inputs / name) == digest, name
    binding = json.loads((inputs / 'binding.json').read_text())
    assert sha(inputs / 'synth.dcp') == binding['dcp_sha256']
    artifacts = collection / 'artifacts'
    rows = [line.split('\t') for line in (artifacts / 'mux_pins.tsv').read_text().splitlines()]
    pins = {row[0]: row for row in rows if row[0] != 'PROPERTY'}
    assert len(pins) == 9 and len(rows) == 11
    for name in ['CE0', 'CE1']:
        assert pins[name][4] == 'VCC', pins[name]
    for name in ['IGNORE0', 'IGNORE1']:
        assert pins[name][4] == 'GND', pins[name]
    for name in ['S0', 'S1']:
        assert pins[name][4] == 'FDRE', pins[name]
    assert pins['S0'][3] == pins['S1'][3], 'Selection drivers differ'
    props = {row[1]: row[2] for row in rows if row[0] == 'PROPERTY'}
    assert props['IS_S0_INVERTED'] in {'1', "1'b1"}, props
    assert props['IS_S1_INVERTED'] in {'', '0', "1'b0"}, props
    # An omitted property is not evidence of its effective default.
    polarity_qualified = props['IS_S1_INVERTED'] in {'0', "1'b0"}
    prior = [line.split('\t') for line in (inputs / 'prior_guards.tsv').read_text().splitlines()]
    guards = [line.split('\t') for line in (artifacts / 'fresh_guards.tsv').read_text().splitlines()]
    assert len(guards) == len(prior) == 16
    assert len({tuple(row[:2]) for row in guards}) == 16
    assert [row[:2] for row in guards] == [row[:2] for row in prior]
    for row in guards:
        assert len(row) == 4 and float(row[2]) == float(row[3])
    clocks = (artifacts / 'clock_signature.tsv').read_text().splitlines()
    assert clocks and len(clocks) == len(set(clocks))
    assert (artifacts / 'scope.txt').read_text().strip() == 'READ_ONLY_NEW_SOURCE_BASELINE_NO_CONSTRAINT_CHANGE_NO_ROUTE_NO_HARDWARE'
    for name in ['loaded.xdc', 'check_timing.rpt', 'cdc_details.rpt']:
        assert (artifacts / name).stat().st_size > 0, name
    return {'status': 'NEW_SOURCE_MUX_CONNECTIVITY_AND_BASELINE_REVIEWED',
            'job_id': job['id'], 'fixture': binding['fixture'],
            'input_hashes': job['spec']['inputs'],
            'artifact_hashes': {p.name: sha(p) for p in artifacts.iterdir() if p.is_file()},
            'fresh_timed_guards': 16, 'clock_count': len(clocks),
            'mux_selection_driver': pins['S0'][3], 'inversions': props, 'polarity_qualified': polarity_qualified,
            'unresolved': [] if polarity_qualified else ['Effective S1 inversion not exported by get_property'],
            'accounting': job['result'], 'hardware_access': False,
            'cdc_qualified': False, 'timing_qualified': False,
            'scope': 'Actual synthesized control topology and fresh baseline only; no CDC waiver or phase/physical qualification.'}
