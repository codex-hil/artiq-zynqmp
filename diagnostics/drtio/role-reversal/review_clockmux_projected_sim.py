# SPDX-License-Identifier: LGPL-3.0-or-later
"""Review exported-instance simulation receipts and provenance without evaluation."""
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def review(collection, inputs):
    collection, inputs = Path(collection), Path(inputs)
    job = json.loads((collection/'job.json').read_text())
    assert job['state'] == 'completed' and job['result']['exit_code'] == 0
    for name, value in job['spec']['inputs'].items():
        assert digest(inputs/name) == value, name
    binding = json.loads((inputs/'binding.json').read_text())
    for name, value in binding['input_hashes'].items():
        assert digest(inputs/name) == value, name
    a = collection/'artifacts'
    scope = json.loads((a/'scope.json').read_text())
    assert scope['status'] == 'EXPORTED_INSTANCE_FUNCTIONAL_AND_ELABORATED_PARAMETERS_PASS'
    assert scope['vendor_models_modified'] is False
    assert scope['S1_value_from_actual_elaboration'] == 0
    assert all(scope[k] is False for k in ['timing_backannotated','metastability_simulated','physical_clock_or_CDC_qualified','hardware_access'])
    rows = {(r['fixture'], r['case']): r for r in scope['results']}
    assert len(rows) == len(scope['results']) == 8
    observations = []
    for tag in ['v11', 'v21']:
        raw = (inputs/f'{tag}_instance.v').read_text()
        actual = (a/f'{tag}_actual.v').read_text()
        assert actual.count(raw) == 1, 'Exported instance bytes changed'
        assert re.search(r'\.IS_S1_INVERTED\s*\(', raw) is None
        for label in ['actual','wrong_s0','wrong_s1','swapped_inputs']:
            r = rows[(tag,label)]
            assert r['expected_pass'] is (label == 'actual')
            assert (a/f'{tag}_{label}_compile.log').is_file()
            log = (a/f'{tag}_{label}_simulation.log').read_text()
            if label == 'actual':
                assert r['simulation_exit_code'] == 0
                assert 'PROJECTED_PARAMETERS_PASS S0=1 S1=0 OTHER_INV=0 PRESELECT_I0=TRUE SIM_DEVICE=7SERIES' in log
                match = re.search(r'CLOCKMUX_VENDOR_FUNCTIONAL_PASS changes=(\d+) candidate_edges=(\d+) original_short_pulses=(\d+)',log)
                assert match and int(match[1]) == 256 and int(match[2]) >= 256
                observations.append({'fixture':tag,'changes':int(match[1]),'candidate_edges':int(match[2]),'original_short_pulses':int(match[3])})
            else:
                assert r['simulation_exit_code'] != 0
                assert 'FATAL:' in log and ('Projected parameter mismatch' in log or 'Candidate failed stable selection' in log)
                assert 'CLOCKMUX_VENDOR_FUNCTIONAL_PASS' not in log
                assert (a/f'{tag}_{label}.v').read_text() != actual
    return {'status':'EXPORTED_CLOCK_INSTANCE_SIMULATION_INDEPENDENT_REVIEW_PASS',
            'job_id':job['id'],'input_hashes':job['spec']['inputs'],
            'query_job':binding['query_job'],'query_dcp_input_hashes':binding['query_dcp_input_hashes'],
            'vendor_reference_job':binding['qualified_model_test_job'],
            'artifact_hashes':{p.name:digest(p) for p in a.iterdir() if p.is_file()},
            'observations':observations,'semantic_negative_controls_refused':6,
            'exported_model_S0_inverted':1,'exported_model_S1_inverted':0,
            'S1_evidence':'Actual exported instance omits S1 override; hierarchical parameter read under bound unmodified vendor model elaborates to0. Not inferred from blank get_property.',
            'accounting':job['result'],'hardware_access':False,'cdc_qualified':False,'routed_timing_qualified':False,
            'scope':'Exact exported clock-instance projection only, ideal drifting clocks, finite256-switch tests. No stopped-clock/PVT/SDF/metastability or full FPGA/physical phase qualification; original also has zero short pulses in this test.'}
