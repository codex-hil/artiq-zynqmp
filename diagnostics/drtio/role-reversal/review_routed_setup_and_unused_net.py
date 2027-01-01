# SPDX-License-Identifier: LGPL-3.0-or-later
"""Verify negative-path census and unused synchronizer output observations."""
import collections
import hashlib
import json
from pathlib import Path
from review_satellite_mr_ff_candidate import data


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def review(collection, inputs):
    collection, inputs = Path(collection), Path(inputs)
    job=json.loads((collection/'job.json').read_text())
    assert job['state']=='completed' and job['result']['exit_code']==0
    for name,value in job['spec']['inputs'].items():assert sha(inputs/name)==value,name
    binding=json.loads((inputs/'binding.json').read_text())
    assert sha(inputs/'routed.dcp')==binding['routed_dcp_sha256']
    a=collection/'artifacts'
    paths=[line.split('\t') for line in (a/'failing_setup_paths.tsv').read_text().splitlines()]
    assert len(paths)==int(binding['reported_setup_failing_endpoints'])<binding['path_cap']
    assert len({r[2] for r in paths})==len(paths)
    for r in paths:
        assert len(r)==8 and r[0]=='PATH' and r[3:5]==['sys_clk','sys_clk']
        assert float(r[5])<0 and float(r[6])==8 and float(r[7])>0
    if paths:assert abs(min(float(r[5]) for r in paths)-binding['reported_WNS'])<1e-6
    rows=[line.split('\t') for line in (a/'unused_net.tsv').read_text().splitlines()]
    assert {r[0] for r in rows}=={'NET','CELL','PIN'}
    nets=[r for r in rows if r[0]=='NET'];assert len(nets)==1
    net=nets[0];assert len(net)==6 and net[1]==binding['exact_rtstat_warning_net']
    assert data('list',net[2])==[net[1]] and not data('list',net[4]) and not data('list',net[5])
    cells={r[1]:r for r in rows if r[0]=='CELL'}
    assert len(cells)==sum(r[0]=='CELL' for r in rows)==2
    assert set(cells)=={'TARGET_DRIVER','PREVIOUS_STAGE'}
    target,previous=cells['TARGET_DRIVER'],cells['PREVIOUS_STAGE']
    for row in cells.values():assert len(row)==10 and row[3:6]==['FDRE','1','1'] and row[9]=="1'b0"
    assert data('list',net[3])==[target[2]+'/Q']
    assert previous[6]=='true'
    pins={(r[1],r[3]):r for r in rows if r[0]=='PIN'}
    assert len(pins)==sum(r[0]=='PIN' for r in rows)==10
    for role,cell in cells.items():
        assert {k for c,k in pins if c==role}=={'C','CE','D','Q','R'}
        for pin in ['C','CE','D','Q','R']:
            row=pins[(role,pin)];assert len(row)==7 and row[2]==cell[2]+'/'+pin
        assert data('list',pins[(role,'C')][6])==['sys_clk']
    assert data('list',pins[('TARGET_DRIVER','D')][5])==[previous[2]+'/Q']
    assert pins[('TARGET_DRIVER','Q')][4]==net[1]
    assert (a/'failing_setup_details.rpt').stat().st_size>0
    assert (a/'scope.txt').read_text().strip()=='READ_ONLY_ROUTED_NEGATIVE_SETUP_AND_EXACT_WARNING_NET_NO_VALUE_ALIAS_OR_SAFETY_INFERENCE_NO_HARDWARE'
    return {'status':'ROUTED_PATH_CENSUS_AND_UNUSED_OUTPUT_OBSERVATIONS_REVIEWED','job_id':job['id'],'fixture':binding['fixture'],
            'input_hashes':job['spec']['inputs'],'artifact_hashes':{p.name:sha(p) for p in a.iterdir() if p.is_file()},
            'failing_setup_endpoints':len(paths),'startpoint_counts':dict(collections.Counter(r[1] for r in paths)),
            'failing_paths':paths,'RTSTAT10_net':net[1],'net_segments':data('list',net[2]),'sink_pins':[],'top_ports':[],
            'retained_sync_cells':cells,'driver_d_to_previous_q_verified':True,'output_value_inferred':False,'warning_waived':False,
            'accounting':job['result'],'hardware_access':False,'cdc_qualified':False,
            'scope':'Actual routed negative setup census under existing constraints and bounded unused-output graph only. No path/clock exception, state value, alias or overall CDC/physical safety inference.'}
