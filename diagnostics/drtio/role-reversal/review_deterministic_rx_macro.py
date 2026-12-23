# SPDX-License-Identifier: LGPL-3.0-or-later
"""Data-only independent review of the complete synthesized RX macro census."""
import collections
import hashlib
import json
from pathlib import Path
import re
from review_satellite_mr_ff_candidate import data


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def review(collection, inputs, source_top):
    collection, inputs, source_top = map(Path, (collection, inputs, source_top))
    job = json.loads((collection/'job.json').read_text())
    assert job['state'] == 'completed' and job['result']['exit_code'] == 0
    for name, value in job['spec']['inputs'].items():
        assert sha(inputs/name) == value, name
    binding = json.loads((inputs/'binding.json').read_text())
    assert sha(inputs/'synth.dcp') == binding['combined_dcp_sha256']
    assert sha(source_top) == binding['source_top_sha256']
    source_cells = {name:rloc for rloc,name in re.findall(r'\(\* HU_SET = "drtio_rx_synchronizer", RLOC = "(X[01]Y[0-9]+)" \*\) FD (FD(?:_[0-9]+)?)\(',source_top.read_text())}
    assert len(source_cells) == 52
    expected_rows = [line.split('\t') for line in (inputs/'expected_cells.tsv').read_text().splitlines()]
    expected = dict(expected_rows)
    assert len(expected) == len(expected_rows) == 48
    assert all(source_cells[c] == r for c,r in expected.items())
    targets = [tuple(line.split('\t')) for line in (inputs/'targets.tsv').read_text().splitlines()]
    assert len(targets) == len(set(targets)) == 24
    classes = [line.split('\t') for line in (inputs/'target_classes.tsv').read_text().splitlines()]
    assert collections.Counter(r[0] for r in classes) == {'CDC-1':16,'CDC-2':8}
    assert {(r[1],r[2]) for r in classes} == set(targets)
    rows = [line.split('\t') for line in (collection/'artifacts/macro.tsv').read_text().splitlines()]
    assert {r[0] for r in rows} == {'PAIR','CELL','PIN','CLOCKS','GROUP'}
    cells = {r[1]:r for r in rows if r[0]=='CELL'}
    assert len(cells) == sum(r[0]=='CELL' for r in rows) == 48
    assert set(cells) == set(expected)
    for name, row in cells.items():
        assert len(row) == 10 and row[2:5] == ['FDRE','drtio_rx_synchronizer',expected[name]]
        assert row[9] in {"1'b0",'0'}
    groups = [r for r in rows if r[0]=='GROUP']
    assert len(groups) == 1
    group_cells = data('list',groups[0][1])
    assert len(group_cells) == len(set(group_cells)) == 48 and set(group_cells) == set(expected)
    pairs = [r for r in rows if r[0]=='PAIR']
    assert len(pairs) == 24 and {(r[1],r[2]) for r in pairs} == set(targets)
    ys = []
    for row in pairs:
        assert len(row) == 6
        source = row[1].removesuffix('/C'); dest = row[2].removesuffix('/D')
        assert row[1] == source+'/C' and row[2] == dest+'/D'
        assert row[3] == source+'/Q' and data('list',row[5]) == [source+'/Q']
        y = re.fullmatch(r'X0Y(\d+)',expected[source]); assert y
        assert expected[dest] == 'X1Y'+y[1]
        ys.append(int(y[1]))
    assert sorted(ys) == list(range(2,26))
    assert all(len(r)==8 and r[2]==r[1]+'/'+r[3] for r in rows if r[0]=='PIN')
    pins = {(r[1],r[3]):r for r in rows if r[0]=='PIN'}
    assert len(pins) == sum(r[0]=='PIN' for r in rows) == 48*5
    for cell in cells:
        assert {k for c,k in pins if c==cell} == {'C','D','Q','CE','R'}
        for control, ref in [('CE','VCC'),('R','GND')]:
            row = pins[(cell,control)]
            assert len(row) == 8 and row[4]=='IN' and data('list',row[7])==[ref]
    clocks = [r for r in rows if r[0]=='CLOCKS']
    assert len(clocks) == 24
    assert {(r[1],r[3].removesuffix('/C')+'/D') for r in clocks} == set(targets)
    source_clock = 'gtp58_rxoutclk' if binding['fixture']=='v1.1' else 'genericsatellite_gtp58_rxoutclk'
    for row in clocks:
        assert len(row)==5 and data('list',row[2])==[source_clock] and data('list',row[4])==['sys_clk']
        assert (row[1],row[3].removesuffix('/C')+'/D') in set(targets)
    scope = (collection/'artifacts/scope.txt').read_text().strip()
    assert scope == 'READ_ONLY_24_RX_MACRO_PAIRS_SOURCE_BOUND_FULL_CENSUS_NOT_PLACED_ROUTED_PHASE_OR_CDC_QUALIFICATION_NO_HARDWARE'
    return {'status':'FULL_SYNTHESIZED_RX_MACRO_STRUCTURAL_REVIEW_PASS','fixture':binding['fixture'],'job_id':job['id'],
            'input_hashes':job['spec']['inputs'],'source_top_sha256':sha(source_top),'synthesized_pairs':24,'synthesized_cells':48,
            'source_cells':52,'source_only_cells':sorted(set(source_cells)-set(expected)),
            'relative_rows':sorted(ys),'clock_pair':[source_clock,'sys_clk'],'controls':'All48 FDRE CE=VCC/R=GND/INIT=0',
            'placed_cells_observed':sum(bool(row[5]) for row in cells.values()),
            'artifact_hashes':{p.name:sha(p) for p in (collection/'artifacts').iterdir() if p.is_file()},
            'accounting':job['result'],'hardware_access':False,'placement_qualified':False,'phase_qualified':False,'cdc_qualified':False,
            'scope':'Exact source-relative constraints and wiring on synthesized DCP only; no physical placement/routing/delay/calibration safety claim.'}


def review_unused_source_outputs(source_top, source_digest, fixture):
    """Only source observability of two unused output leaves; never infer zeros."""
    source_top = Path(source_top)
    assert sha(source_top) == source_digest
    text = source_top.read_text()
    prefix = {'v1.1':'', 'v2.1':'genericsatellite_'}[fixture]
    names = [prefix+'drtiosatellite_link_layer_rx_aux_stb_drtiosatellite_synchronized0',
             prefix+'drtiosatellite_link_layer_rx_aux_frame_drtiosatellite_synchronized1']
    lhs = re.findall(r'assign\s+\{([^{};]+)\}\s*=\s*clockdomainsrenamer0_dout\s*;',text)
    assert len(lhs)==1
    members = [x.strip() for x in lhs[0].split(',')]
    assert members[-2:]==names[::-1]
    for name in names:
        assert len(re.findall(r'\b'+re.escape(name)+r'\b',text))==2
        assert len(re.findall(r'\bwire\s+'+re.escape(name)+r'\s*;',text))==1
    assert len(re.findall(r'\bclockdomainsrenamer0_dout\b',text))==28
    assert 'wire [25:0] clockdomainsrenamer0_dout;' in text
    for bit, first, second in [(0,'FD','FD_1'),(1,'FD_2','FD_3')]:
        for cell, expected_q in [(first,f'clockdomainsrenamer0_inter[{bit}]'),(second,f'clockdomainsrenamer0_dout[{bit}]')]:
            instances = re.findall(r'\bFD\s+'+re.escape(cell)+r'\((.*?)\);',text,re.S)
            assert len(instances)==1 and '.Q('+expected_q+')' in instances[0]
    return {'status':'TWO_SOURCE_OUTPUT_LEAVES_UNUSED_REFERENCE_CENSUS_PASS',
            'source_top_sha256':source_digest,'fixture':fixture,'output_leaves':names,
            'source_cells':['FD','FD_1','FD_2','FD_3'],'net_vector_references':28,
            'leaf_references_each':2,'value_zero_inferred':False,'optimizer_action_observed':False,
            'scope':'Exact source reference census: one declaration and one concatenation assignment per leaf, no other consumers; no synthesized absent-net value or full-design equivalence claim.'}
