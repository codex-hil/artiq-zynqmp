# SPDX-License-Identifier: LGPL-3.0-or-later
"""Prepare bounded explicit-fixture XDC copies from actual clock-family evidence."""
import collections
import hashlib
from review_satellite_mr_ff_candidate import data


def prepare(source, review):
    fixture = review['fixture']
    count, self_id = {'v1.1': (8, 6), 'v2.1': (9, 7)}[fixture]
    binding, audit = review['binding'], review['audit']
    assert binding['fixture'] == fixture
    assert hashlib.sha256(source.encode()).hexdigest() == binding['source_xdc_sha256'], 'Source XDC binding changed'
    groups = audit['groups']
    assert len(groups) == len(binding['groups']) == count
    assert {g['id'] for g in groups} == set(range(count))
    originals = {g['id']: g['original_command'] for g in binding['groups']}
    commands = data('commands', source)
    assert [c for c in commands if c.startswith('set_clock_groups ')] == [originals[i] for i in range(count)]
    assert len(review['self_groups']) == 1
    assert review['self_groups'][0]['id'] == self_id
    assert review['self_groups'][0]['primary_roots'] == ['clk125_gtp_p']
    before_cuts, seen, remove = set(), {}, {}
    for group in groups:
        i = group['id']
        a, b = set(group['a']), set(group['b'])
        assert a and b
        if a & b:
            assert a == b, 'Partial self-overlap needs separate review'
            assert sorted(a) == review['self_groups'][0]['clocks']
            remove[i] = 'Same clock family on both sides; not a valid async cut'
            continue
        cuts = frozenset(tuple(sorted((x, y))) for x in a for y in b)
        before_cuts.update(cuts)
        if cuts in seen:
            remove[seen[cuts]] = 'Redundant cut set; retain later equivalent definition'
        seen[cuts] = i
    assert set(remove) == {0, self_id}, 'Unexpected explicit-fixture cleanup scope'
    assert len(before_cuts) == review['valid_distinct_async_pairs']
    result = source
    for i in remove:
        assert result.count(originals[i]) == 1
        result = result.replace(originals[i], '', 1)
    after_cuts = set()
    for group in groups:
        if group['id'] not in remove:
            assert not set(group['a']) & set(group['b'])
            after_cuts.update(tuple(sorted((x, y))) for x in group['a'] for y in group['b'])
    assert before_cuts == after_cuts
    before, after = collections.Counter(commands), collections.Counter(data('commands', result))
    assert not after-before
    assert before-after == collections.Counter(originals[i] for i in remove)
    return result, {'status': 'BOUND_EXPLICIT_CLOCK_CLEANUP_PREPARED_NOT_VENDOR_TESTED',
                    'fixture': fixture, 'removed_original_group_ids': remove,
                    'valid_async_clock_pairs_unchanged': len(before_cuts),
                    'source_sha256': hashlib.sha256(source.encode()).hexdigest(),
                    'candidate_sha256': hashlib.sha256(result.encode()).hexdigest(),
                    'other_xdc_commands_changed': False, 'deployment': False,
                    'hardware_access': False, 'timing_qualified': False,
                    'scope': 'Static cut-set model excludes invalid self-family cuts; no vendor or whole-CDC signoff.'}
