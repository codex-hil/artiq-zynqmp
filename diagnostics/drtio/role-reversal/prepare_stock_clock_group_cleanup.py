# SPDX-License-Identifier: LGPL-3.0-or-later
"""Prepare stock-only XDC copy from bound actual clock-family observations."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
from review_satellite_mr_ff_candidate import data


def prepare(source, binding, audit):
    assert hashlib.sha256(source.encode()).hexdigest() == binding['source_xdc_sha256'], 'Source XDC binding changed'
    commands = data('commands', source)
    observed = audit['groups']
    assert len(observed) == len(binding['groups']) == 10
    assert {g['id'] for g in observed} == set(range(10))
    by_id = {g['id']: g for g in binding['groups']}
    assert [c for c in commands if c.startswith('set_clock_groups ')] == [by_id[i]['original_command'] for i in range(10)]
    cuts_before = set()
    seen = {}
    remove = {}
    for group in observed:
        i = group['id']
        a, b = set(group['a']), set(group['b'])
        assert a and b
        if a & b:
            assert a == b, 'Partial self-overlap needs separate review'
            remove[i] = 'Identical clock set on both sides; do not treat as valid async cut'
            continue
        cuts = frozenset(tuple(sorted((x, y))) for x in a for y in b)
        cuts_before.update(cuts)
        if cuts in seen:
            remove[seen[cuts]] = 'Redundant cut set; retain later equivalent definition'
        seen[cuts] = i
    assert set(remove) == {0, 8}, 'Unexpected stock fixture cleanup scope'
    result = source
    for i in remove:
        command = by_id[i]['original_command']
        assert result.count(command) == 1
        result = result.replace(command, '', 1)
    cuts_after = set()
    for group in observed:
        if group['id'] not in remove:
            assert not set(group['a']) & set(group['b'])
            cuts_after.update(tuple(sorted((x, y))) for x in group['a'] for y in group['b'])
    assert cuts_before == cuts_after
    before = collections.Counter(commands)
    after = collections.Counter(data('commands', result))
    assert not after-before
    assert before-after == collections.Counter(by_id[i]['original_command'] for i in remove)
    return result, {'status': 'BOUND_STOCK_CLOCK_CLEANUP_PREPARED_NOT_VENDOR_TESTED',
                    'removed_original_group_ids': remove,
                    'valid_async_clock_pairs_unchanged': len(cuts_before),
                    'other_xdc_commands_changed': False,
                    'source_sha256': hashlib.sha256(source.encode()).hexdigest(),
                    'candidate_sha256': hashlib.sha256(result.encode()).hexdigest(),
                    'scope': 'Stock fixture only; self-overlap excluded from valid-cut model. No claim about vendor acceptance or timing signoff.',
                    'hardware_access': False, 'deployment': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ['source', 'binding', 'audit', 'output', 'report']:
        p.add_argument(name, type=Path)
    a = p.parse_args()
    text, report = prepare(a.source.read_text(), json.loads(a.binding.read_text()), json.loads(a.audit.read_text()))
    a.output.write_text(text)
    a.report.write_text(json.dumps(report, indent=2)+'\n')
