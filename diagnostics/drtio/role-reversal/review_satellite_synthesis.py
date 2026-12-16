# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read collected synthesis evidence; never invoke tools or qualify physical HW."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def review(collection, inputs, revision):
    if (collection / 'job.json').is_file():
        job = json.loads((collection / 'job.json').read_text())
    else:
        finished = json.loads((collection / 'finished.json').read_text())
        measured = json.loads((collection / 'artifacts/diagnostic_result.json').read_text())
        manifest = json.loads((collection / 'input-manifest.json').read_text())
        if finished['exit_code'] != 0 or measured['exit_code'] != 0 or measured['diagnostic_timeout']:
            raise ValueError('No completed exit0 synthesis to review')
        job = {'id': inputs.name, 'state': 'completed', 'result': measured,
               'spec': {'inputs': manifest['files']}}
    result = job.get('result') or {}
    if job['state'] != 'completed' or result.get('exit_code') != 0:
        raise ValueError('No completed exit0 synthesis to review')
    for name, digest in job['spec']['inputs'].items():
        if sha(inputs / name) != digest:
            raise ValueError('Input hash mismatch: ' + name)
    closure = json.loads((inputs / 'source-closure.json').read_text())
    if closure['revision_fixture'] != revision or closure['physical_revision_selected']:
        raise ValueError('Wrong fixture or physical revision claim')
    artifacts = collection / 'artifacts'
    required = ['synth.dcp', 'utilization.rpt', 'timing_synth.rpt', 'clocks.rpt',
                'cdc.rpt', 'constraint_objects.txt', 'exception_report_status.txt',
                'applied.xdc', 'synthesis_done.txt']
    for name in required:
        if not (artifacts / name).is_file() or not (artifacts / name).stat().st_size:
            raise ValueError('Missing actual output: ' + name)
    if (artifacts / 'synthesis_done.txt').read_text().strip() != 'SYNTHESIS_ONLY_DONE NO_ROUTE_NO_BITSTREAM_NO_HARDWARE':
        raise ValueError('Unexpected completion sentinel')
    objects = (artifacts / 'constraint_objects.txt').read_text()
    count = int(re.search(r'^GTP_COUNT (\d+)$', objects, re.M).group(1))
    expected = {'v1.1': 2, 'v2.1': 3}[revision]
    if count != expected:
        raise ValueError('Mapped GTP count mismatch')
    expected_pins = [('D5', 'C5', 'D11', 'C11'), ('B6', 'A6', 'B10', 'A10')]
    if expected == 3:
        expected_pins.append(('D7', 'C7', 'D9', 'C9'))
    for i, pins in enumerate(expected_pins):
        for field, pin in zip(['txp', 'txn', 'rxp', 'rxn'], pins):
            name = 'sfp_' + field + ('_' + str(i) if i else '')
            # After synthesis LOC can be an IPAD/OPAD site, not a package ball.
            if not re.search(r'^PORT ' + name + r' LOC=\S+ PACKAGE_PIN=' + pin + r'$', objects, re.M):
                raise ValueError('Mapped package pin mismatch: ' + name)
    rx = re.findall(r'^PIN .*?/RXOUTCLK NET=(.*?) CLOCK=(.*?)$', objects, re.M)
    if len(rx) != expected or any(not clock.strip() for net, clock in rx):
        raise ValueError('Missing mapped RX clock')
    net_count = int(re.search(r'^MR_FF_NET_COUNT (\d+)$', objects, re.M).group(1))
    cell_count = int(re.search(r'^MR_FF_CELL_COUNT (\d+)$', objects, re.M).group(1))
    return {'status': 'SYNTHESIS_OUTPUT_PIN_CLOCK_INVENTORY_CHECKED',
            'job_id': job['id'], 'revision_fixture': revision,
            'input_hashes': job['spec']['inputs'], 'gtp_count': count,
            'rx_clock_bindings': rx, 'mr_ff_net_count': net_count,
            'mr_ff_cell_count': cell_count,
            'mr_ff_exception_effectiveness': 'REQUIRES_EXCEPTION_COVERAGE_REVIEW',
            'artifact_hashes': {str(p.relative_to(artifacts)): sha(p)
                                for p in artifacts.rglob('*') if p.is_file()},
            'accounting': result, 'timing_qualified': False,
            'cdc_qualified': False, 'physical_board_selected': False,
            'hardware_access': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('collection', type=Path)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('revision', choices=['v1.1', 'v2.1'])
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = review(args.collection, args.inputs, args.revision)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
