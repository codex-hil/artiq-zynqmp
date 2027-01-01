# SPDX-License-Identifier: LGPL-3.0-or-later
"""Independent review of the explicitly bounded fanout/placement optimization trial."""
import collections
import hashlib
import json
from pathlib import Path
import re
from review_combined_satellite_constraints import commands
from review_satellite_mr_ff_candidate import data


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def drc(path):
    rows = re.findall(r'^\|\s*([A-Z0-9_-]+)\s*\|\s*(Warning|Critical Warning|Error|Info)\s*\|[^\n]*?\|\s*(\d+)\s*\|',Path(path).read_text(),re.M)
    assert rows, 'No DRC summary parsed'
    assert len({r[0] for r in rows})==len(rows)
    return {name:{'severity':severity,'count':int(count)} for name,severity,count in rows}


def review(collection, inputs):
    collection, inputs = Path(collection), Path(inputs)
    job = json.loads((collection/'job.json').read_text())
    assert job['state']=='completed' and job['result']['exit_code']==0
    for name,value in job['spec']['inputs'].items():
        assert sha(inputs/name)==value,name
    binding=json.loads((inputs/'binding.json').read_text())
    assert binding['phys_opt_options']==['-placement_opt'] and binding['retiming_enabled'] is False
    assert binding['input_state']=='fully_routed'
    assert sha(inputs/'placed.dcp')==binding['input_placed_dcp_sha256']
    expected=dict(line.split('\t') for line in (inputs/'expected_cells.tsv').read_text().splitlines())
    targets={tuple(line.split('\t')) for line in (inputs/'targets.tsv').read_text().splitlines()}
    assert len(expected)==48 and len(targets)==24
    a=collection/'artifacts'
    clock_rows=lambda p: collections.Counter(tuple(l.split('\t')) for l in p.read_text().splitlines())
    clocks=clock_rows(inputs/'expected_clocks.tsv')
    for phase in ['before','physopt','routed']:
        assert clock_rows(a/f'{phase}_clocks.tsv')==clocks
    assert commands(a/'before.xdc')==commands(inputs/'expected_before.xdc')
    assert commands(a/'physopt.xdc')==commands(a/'before.xdc')
    assert commands(a/'routed.xdc')==commands(a/'before.xdc')
    snapshots={}
    source_clock='gtp58_rxoutclk' if binding['fixture']=='v1.1' else 'genericsatellite_gtp58_rxoutclk'
    for phase in ['before','physopt','routed']:
        rows=[l.split('\t') for l in (a/f'{phase}_macro.tsv').read_text().splitlines()]
        assert all(r[1]==phase for r in rows)
        assert {r[0] for r in rows}=={'GROUP','CELL','PIN','CLOCKS','PAIR'}
        cells={r[2]:r for r in rows if r[0]=='CELL'}
        assert len(cells)==sum(r[0]=='CELL' for r in rows)==48 and set(cells)==set(expected)
        group=[r for r in rows if r[0]=='GROUP'];assert len(group)==1
        members=data('list',group[0][2]);assert len(members)==len(set(members))==48 and set(members)==set(expected)
        for name,row in cells.items():
            assert len(row)==11 and row[3:6]==['FDRE','drtio_rx_synchronizer',expected[name]]
            assert row[10] in {"1'b0",'0'}
            assert row[6] and row[7]
        pins={(r[2],r[4]):r for r in rows if r[0]=='PIN'}
        assert len(pins)==sum(r[0]=='PIN' for r in rows)==48*5
        for name in cells:
            assert {k for c,k in pins if c==name}=={'C','D','Q','CE','R'}
            for control,reference in [('CE','VCC'),('R','GND')]:
                row=pins[(name,control)];assert len(row)==8 and data('list',row[7])==[reference]
        pairs=[r for r in rows if r[0]=='PAIR'];assert len(pairs)==24
        assert {(r[2],r[3]) for r in pairs}==targets
        for row in pairs:
            assert len(row)==5 and data('list',row[4])==[row[2].removesuffix('/C')+'/Q']
        cc=[r for r in rows if r[0]=='CLOCKS'];assert len(cc)==48 and {r[2] for r in cc}==set(expected)
        for row in cc:
            assert len(row)==4
            assert data('list',row[3])==[source_clock if expected[row[2]].startswith('X0') else 'sys_clk']
        snapshots[phase]=cells
    placed=snapshots['routed']
    assert len({(r[6],r[7]) for r in placed.values()})==48
    coordinates={}
    for name,row in placed.items():
        match=re.fullmatch(r'SLICE_X(\d+)Y(\d+)',row[6]);assert match
        coordinates[name]=tuple(map(int,match.groups()))
    deltas=[]
    for source,dest in sorted(targets):
        x,y=coordinates[source.removesuffix('/C')];u,v=coordinates[dest.removesuffix('/D')]
        deltas.append((u-x,v-y))
    stages=[l.split('\t') for l in (a/'stages.tsv').read_text().splitlines()]
    assert [(r[0],r[1]) for r in stages]==[(p,s) for p in ['open','physopt','route'] for s in ['START','DONE']]
    assert list(map(lambda r:int(r[2]),stages))==sorted(int(r[2]) for r in stages)
    before_drc,placed_drc=drc(a/'before_drc.rpt'),drc(a/'routed_drc.rpt')
    assert drc(a/'physopt_drc.rpt')==before_drc
    assert placed_drc==before_drc
    assert placed_drc.get('RTSTAT-10')=={'severity':'Warning','count':1}
    rtstat=re.search(r'RTSTAT-10#1 Warning\s+No routable loads\s+(\d+) net\(s\).*?net\(s\) are ([^\n]+)',(a/'routed_drc.rpt').read_text(),re.S)
    assert rtstat and int(rtstat[1])==1
    no_load_nets=[n.strip().rstrip('.') for n in rtstat[2].split(',')]
    assert len(no_load_nets)==1
    flags=dict(line.split('\t') for line in (a/'route_flags.tsv').read_text().splitlines())
    assert flags=={'ROUTED_FULLY':'1','ERRORS_IN_ROUTES':'0'}
    route_counts={k:int(v) for k,v in re.findall(r'# of ([a-z ]+)\.+\s*:\s*(\d+)\s*:',(a/'route_status.rpt').read_text())}
    assert route_counts['routable nets']==route_counts['fully routed nets']>0
    assert route_counts['nets with routing errors']==0
    assert route_counts['logical nets']==route_counts['nets not needing routing']+route_counts['routable nets']
    assert all(r['severity'] not in {'Error','Critical Warning'} for r in placed_drc.values())
    report=(a/'routed_timing.rpt').read_text().split('Design Timing Summary',1)[1]
    numeric=[l.split() for l in report.splitlines() if re.fullmatch(r'\s*-?\d+\.\d+(?:\s+-?\d+(?:\.\d+)?){11}\s*',l)]
    assert numeric
    values=list(map(float,numeric[0]));assert len(values)==12
    timing=dict(zip(['WNS','TNS','setup_failing','setup_total','WHS','THS','hold_failing','hold_total','WPWS','TPWS','pulse_failing','pulse_total'],values))
    checks=dict((name,int(count)) for name,count in re.findall(r'^\d+\. checking (\w+) \((\d+)\)',(a/'check_timing.rpt').read_text(),re.M))
    assert checks and checks['no_clock']==0 and checks['unconstrained_internal_endpoints']==0
    for name in ['phys_opt_help.txt','physopt_placed.dcp','physopt_timing.rpt','physopt_drc.rpt','routed.dcp','routed_cdc.rpt','routed_exception_coverage.rpt','routed_exceptions_ignored.rpt','routed_utilization.rpt']:
        assert (a/name).stat().st_size>0
    assert (a/'scope.txt').read_text().strip()=='ROUTED_DIAGNOSTIC_COPIES_ONLY_NO_BITSTREAM_NO_HARDWARE_NO_CDC_PHASE_SIGNOFF'
    return {'status':'POSTROUTE_PLACEMENT_DIAGNOSTIC_STRUCTURE_AND_ARTIFACT_REVIEW_PASS','job_id':job['id'],'fixture':binding['fixture'],
            'input_hashes':job['spec']['inputs'],'artifact_hashes':{p.name:sha(p) for p in a.iterdir() if p.is_file()},
            'macro_cells_preserved':48,'pairs_preserved':24,'clock_count':sum(clocks.values()),'logical_constraints_unchanged':True,
            'routed_sites':{n:{'LOC':r[6],'BEL':r[7],'RLOC':r[5]} for n,r in placed.items()},
            'observed_pair_site_coordinate_deltas':sorted(set(deltas)),'drc_before_and_after':placed_drc,
            'reported_constrained_timing_met':all(timing[k]>=0 for k in ['WNS','WHS','WPWS']) and all(timing[k]==0 for k in ['TNS','THS','TPWS','setup_failing','hold_failing','pulse_failing']),
            'phys_opt_options':binding['phys_opt_options'],'explicit_retiming_requested':False,
            'reference_v11_route_job':binding['reference_v11_route_job'],'route_counts':route_counts,'native_route_flags':flags,'RTSTAT10_unresolved_nets':no_load_nets,
            'post_route_timing':timing,'check_timing':checks,'accounting':job['result'],
            'routed_timing_qualified':False,'cdc_qualified':False,'phase_qualified':False,'hardware_access':False,
            'scope':'Routed diagnostic only; constrained timing coverage excludes open IO/CDC/phase gates. Site-coordinate deltas do not qualify phase safety. Captured clock signature unchanged; unavailable MASTER_CLOCK properties may be empty. CFGBVS/IO-delay/CDC gates remain open; no voltage assumed.'}
