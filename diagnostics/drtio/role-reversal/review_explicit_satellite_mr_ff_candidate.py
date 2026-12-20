# SPDX-License-Identifier: LGPL-3.0-or-later
"""Review collected candidate artifacts without rerunning Vivado or evaluating XDC."""
import argparse
import base64
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess


def data(mode, text):
    p = subprocess.run(['tclsh', str(Path(__file__).with_name('read_tcl_data.tcl')), mode],
                       input=text, text=True, capture_output=True, check=True)
    return [base64.b64decode(line).decode() for line in p.stdout.splitlines()]


def review(artifacts, inventory, fixture):
    expected_count = {"v1.1": 836, "v2.1": 1159}[fixture]
    rows = [line.split('\t') for line in inventory.read_text().splitlines()]
    cells = [r for r in rows if r[0] == 'CELL']
    nets = [r for r in rows if r[0] == 'NET']
    assert len(cells) == expected_count and all(r[2:4] == ['FDRE', '1'] for r in cells)
    expected = sorted(r[4] for r in cells)
    assert len(set(expected)) == expected_count
    before = collections.Counter(data('commands', (artifacts/'before.xdc').read_text()))
    after = collections.Counter(data('commands', (artifacts/'after.xdc').read_text()))
    removed = list((before-after).elements())
    added = list((after-before).elements())
    assert not removed, 'Existing XDC command removed/changed'
    assert len(added) == 1, 'Expected exactly one added logical Tcl command'
    match = re.fullmatch(r'set_false_path\s+-to\s+\[get_pins\s+\[list\s+(.*)\]\]', added[0], re.S)
    assert match, 'Unexpected candidate command structure'
    actual = data('list', match.group(1))
    assert sorted(actual) == expected, 'Candidate XDC endpoints differ from first-stage D inventory'
    assert (artifacts/'first_stage_d.txt').read_text().splitlines() == expected
    qmap = {r[5]: r for r in cells}
    guards = [line.split('\t') for line in (artifacts/'interstage_guards.tsv').read_text().splitlines()]
    guard_q = {r[0] for r in guards}
    loads = {}
    for r in nets:
        if r[2] not in guard_q:
            continue
        for q in data('list', r[2]):
            loads.setdefault(q, set()).update(data('list', r[3]))
    assert len(guards) == len({tuple(r[:2]) for r in guards}) == 16
    for q, d, first, second in guards:
        assert q in qmap and d in loads[q] and d not in expected
        assert abs(float(first)-float(second)) <= 1e-6
    assert (artifacts/'candidate_scope.txt').read_text().strip() == 'FIRST_STAGE_D_CANDIDATE_ONLY_NO_DEPLOYMENT_NO_TIMING_CDC_SIGNOFF'
    return {'status': 'COLLECTED_EXPLICIT_CANDIDATE_ARTIFACT_REVIEW_PASS', 'fixture': fixture,
            'first_stage_d_endpoints': len(actual), 'unchanged_timed_interstage_guards': 16,
            'guard_clock_counts': dict(collections.Counter(qmap[r[0]][7] for r in guards)),
            'existing_xdc_commands_removed': 0, 'logical_commands_added': 1,
            'added_command_sha256': hashlib.sha256(added[0].encode()).hexdigest(),
            'artifact_hashes': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in artifacts.iterdir() if p.is_file()},
            'inventory_sha256': hashlib.sha256(inventory.read_bytes()).hexdigest(),
            'scope': 'Actual explicit fixture DCP only;16 guards are sampled, not exhaustive path proof.',
            'hardware_access': False, 'deployment': False,
            'timing_qualified': False, 'cdc_qualified': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('artifacts', type=Path)
    p.add_argument('inventory', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('fixture', choices=['v1.1', 'v2.1'])
    a = p.parse_args()
    result = review(a.artifacts, a.inventory, a.fixture)
    a.output.write_text(json.dumps(result, indent=2)+'\n')
