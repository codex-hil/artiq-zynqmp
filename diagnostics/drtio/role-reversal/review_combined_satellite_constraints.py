# SPDX-License-Identifier: LGPL-3.0-or-later
"""Verify combined-constraint artifacts without executing XDC or running Vivado."""
import collections
import hashlib
import json
from pathlib import Path
import re
from review_satellite_mr_ff_candidate import data


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def commands(path):
    return collections.Counter(data('commands', path.read_text()))


def guards(path):
    rows = [line.split('\t') for line in path.read_text().splitlines()]
    assert len(rows) == 16 and all(len(row) == 4 for row in rows)
    assert len({tuple(row[:2]) for row in rows}) == 16
    return {tuple(row[:2]): tuple(map(float, row[2:])) for row in rows}


def review(collection, inputs, fixture, clock_reference):
    job = json.loads((collection/'job.json').read_text())
    assert job['state'] == 'completed' and job['result']['exit_code'] == 0
    for name, digest in job['spec']['inputs'].items():
        assert sha(inputs/name) == digest, 'Input digest changed: ' + name
    binding = json.loads((inputs/'binding.json').read_text())
    count = {'v1.1': 836, 'v2.1': 1159}[fixture]
    assert binding['fixture'] == fixture and binding['first_d_endpoints'] == count
    assert sha(inputs/'original.xdc') == binding['original_xdc_sha256']
    assert sha(inputs/'candidate.xdc') == binding['combined_xdc_sha256']
    original, candidate = commands(inputs/'original.xdc'), commands(inputs/'candidate.xdc')
    assert len(binding['removed_commands']) == 2
    assert original-candidate == collections.Counter(binding['removed_commands'])
    added = list((candidate-original).elements())
    assert len(added) == 1, 'Expected one first-D addition only'
    match = re.fullmatch(r'set_false_path\s+-to\s+\[get_pins\s+\[list\s+(.*)\]\]', added[0], re.S)
    assert match, 'Unexpected new constraint structure'
    rows = [line.split('\t') for line in (inputs/'inventory.tsv').read_text().splitlines()]
    cells = [row for row in rows if row[0] == 'CELL']
    assert len(cells) == count and all(row[2:4] == ['FDRE', '1'] for row in cells)
    endpoints = sorted(row[4] for row in cells)
    assert len(set(endpoints)) == count and sorted(data('list', match[1])) == endpoints
    qmap = {row[5]: row for row in cells}
    loads = {row[2]: set(data('list', row[3])) for row in rows if row[0] == 'NET'}
    a = collection/'artifacts'
    for name, expected in [('original_loaded.xdc', original), ('reloaded_original.xdc', original), ('combined_loaded.xdc', candidate)]:
        assert commands(a/name) == expected, 'Loaded constraint mismatch: ' + name
    expected_guards = guards(inputs/'guards.tsv')
    for (q, d), (first, second) in expected_guards.items():
        assert q in qmap and d in loads[q] and d not in endpoints
        assert abs(first-second) <= 1e-6
    for name in ['original_guards.tsv', 'reloaded_original_guards.tsv', 'combined_guards.tsv']:
        actual = guards(a/name)
        assert actual.keys() == expected_guards.keys()
        for pair, values in actual.items():
            assert all(abs(v-expected_guards[pair][0]) <= 1e-6 for v in values), 'Guard timing changed'
    clock_rows = lambda p: collections.Counter(tuple(line.split('\t')) for line in p.read_text().splitlines())
    assert clock_rows(a/'clock_signature.tsv') == clock_rows(clock_reference), 'Clock signature changed'
    for name in ['candidate_synth.dcp', 'combined_timing.rpt', 'combined_cdc.rpt', 'combined_coverage.rpt', 'combined_ignored.rpt', 'combined_clocks.rpt']:
        assert (a/name).is_file() and (a/name).stat().st_size
    assert (a/'scope.txt').read_text().strip() == 'COMBINED_CONSTRAINT_CANDIDATE_ONLY_NO_ROUTE_NO_BITSTREAM_NO_HARDWARE'
    return {'status': 'COMBINED_CONSTRAINT_ARTIFACT_REVIEW_PASS', 'fixture': fixture, 'job_id': job['id'],
            'first_d_endpoints': count, 'original_commands_removed': binding['removed_commands'],
            'logical_commands_added': 1, 'original_reload_xdc_identical': True, 'loaded_candidate_xdc_exact': True,
            'unchanged_timed_interstage_guards': 16, 'clock_signature_matches_reference': True,
            'clock_reference_sha256': sha(clock_reference), 'input_hashes': job['spec']['inputs'],
            'artifact_hashes': {str(p.relative_to(a)): sha(p) for p in a.rglob('*') if p.is_file()},
            'accounting': job['result'], 'hardware_access': False, 'deployment': False,
            'timing_qualified': False, 'cdc_qualified': False,
            'scope': 'Synthesized candidate only;16 guards sampled, remaining CDC findings need separate review.'}
