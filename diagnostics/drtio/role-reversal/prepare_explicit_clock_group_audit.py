# SPDX-License-Identifier: LGPL-3.0-or-later
"""Generate read-only clock queries from strict, bound explicit-fixture XDC data."""
import hashlib
import re
from review_satellite_mr_ff_candidate import data

QUERY = r'\[get_clocks -include_generated_clocks (?:[A-Za-z0-9_]+|-of \[get_nets [A-Za-z0-9_]+\])\]'
GROUP = re.compile(r'set_clock_groups -asynchronous -group (' + QUERY + r') -group (' + QUERY + r')')


def query(text):
    net = re.fullmatch(r'\[get_clocks -include_generated_clocks -of \[get_nets ([A-Za-z0-9_]+)\]\]', text)
    if net:
        return '[get_clocks -quiet -include_generated_clocks -of_objects [get_nets -quiet {' + net[1] + '}]]'
    clock = re.fullmatch(r'\[get_clocks -include_generated_clocks ([A-Za-z0-9_]+)\]', text)
    if not clock:
        raise ValueError('Unsupported clock query')
    return '[get_clocks -quiet -include_generated_clocks {' + clock[1] + '}]'


def prepare(source, fixture, dcp_sha256):
    count, part = {'v1.1': (8, 'xc7a100tfgg484-2'), 'v2.1': (9, 'xc7a100tfgg484-3')}[fixture]
    if not re.fullmatch('[0-9a-f]{64}', dcp_sha256):
        raise ValueError('Invalid checkpoint digest')
    groups = [c for c in data('commands', source) if c.startswith('set_clock_groups')]
    if len(groups) != count:
        raise ValueError('Unexpected explicit-fixture clock group count')
    lines = ['# SPDX-License-Identifier: LGPL-3.0-or-later',
             '# Read-only queries; never evaluate source constraint commands.',
             'set out $::env(BUILD_ARTIFACTS)', 'open_checkpoint synth.dcp',
             'if {[get_property PART [current_design]] ne "' + part + '"} {error "Fixture part mismatch"}',
             'set f [open $out/clock_groups.tsv w]']
    binding = []
    for i, original in enumerate(groups):
        match = GROUP.fullmatch(original)
        if not match:
            raise ValueError('Unsupported clock-group command grammar')
        lines += ['set a ' + query(match[1]), 'set b ' + query(match[2]),
                  'puts $f "GROUP\\t' + str(i) + '\\t[join [lsort -unique $a] { }]\\t[join [lsort -unique $b] { }]"']
        binding.append({'id': i, 'original_command': original})
    lines += ['close $f', 'set f [open $out/clock_properties.tsv w]',
              'foreach c [lsort [get_clocks]] {',
              '    puts $f "$c\\t[get_property PERIOD $c]\\t[get_property IS_GENERATED $c]\\t[get_property MASTER_CLOCK $c]\\t[get_property SOURCE_PINS $c]"',
              '}', 'close $f', 'report_clocks -file $out/original_clocks.rpt',
              'report_exceptions -ignored -file $out/original_ignored.rpt', 'exit']
    return '\n'.join(lines) + '\n', {'fixture': fixture, 'source_xdc_sha256': hashlib.sha256(source.encode()).hexdigest(),
                                     'dcp_sha256': dcp_sha256, 'groups': binding}
