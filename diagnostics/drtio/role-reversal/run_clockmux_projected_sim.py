# SPDX-License-Identifier: LGPL-3.0-or-later
"""Elaborate exact exported clock instances with bound unmodified vendor models."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

out = Path(os.environ['BUILD_ARTIFACTS'])
binding = json.loads(Path('binding.json').read_text())
for name, digest in binding['input_hashes'].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, name
models = ['vendor/BUFGMUX.v', 'vendor/BUFGMUX_CTRL.v', 'vendor/BUFGCTRL.v', 'vendor/INV.v', 'vendor/glbl.v']
reference = Path('tb_reference.v').read_text()
old = 'BUFGMUX_CTRL candidate_mux(.I0(c0),.I1(c1),.S(select),.O(candidate_out));'
new = 'projected_mux candidate_mux(.I0(c0),.I1(c1),.S(select),.O(candidate_out));'
assert reference.count(old) == 1
assert reference.count('defparam candidate_mux.B0.SIM_DEVICE = "7SERIES";') == 1
text = reference.replace(old, new).replace('defparam candidate_mux.B0.SIM_DEVICE = "7SERIES";', '')
check = '''    if (candidate_mux.BUFGMUX.IS_S0_INVERTED !== 1'b1 ||
        candidate_mux.BUFGMUX.IS_S1_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_CE0_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_CE1_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_I0_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_I1_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_IGNORE0_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.IS_IGNORE1_INVERTED !== 1'b0 ||
        candidate_mux.BUFGMUX.PRESELECT_I0 != "TRUE" ||
        candidate_mux.BUFGMUX.PRESELECT_I1 != "FALSE" ||
        candidate_mux.BUFGMUX.SIM_DEVICE != "7SERIES")
        $fatal(1,"Projected parameter mismatch");
    $display("PROJECTED_PARAMETERS_PASS S0=1 S1=0 OTHER_INV=0 PRESELECT_I0=TRUE SIM_DEVICE=7SERIES");
'''
assert text.count('    #200000; monitor=1;') == 1
text = text.replace('    #200000; monitor=1;', check + '    #200000; monitor=1;')
(out/'tb.v').write_text(text)
results = []
for tag in ['v11', 'v21']:
    raw = Path(f'{tag}_instance.v').read_text()
    match = re.fullmatch(r'BUFGCTRL\s*#\((.*?)\)\s+BUFGMUX\s*\((.*?)\);\s*', raw, re.S)
    assert match, 'Unexpected instance structure'
    def fields(part):
        pairs = re.findall(r'\.(\w+)\(([^()]*)\)', part)
        assert len(pairs) == len(dict(pairs))
        rest = re.sub(r'\.(\w+)\(([^()]*)\)', '', part)
        assert not rest.replace(',', '').strip()
        return dict(pairs)
    params, ports = map(fields, match.groups())
    assert set(params) == {'CE_TYPE_CE0', 'CE_TYPE_CE1', 'INIT_OUT', 'IS_S0_INVERTED', 'PRESELECT_I0', 'PRESELECT_I1', 'SIM_DEVICE', 'STARTUP_SYNC'}
    assert all(re.fullmatch(r'0|1\x27b[01]|"(?:SYNC|TRUE|FALSE|7SERIES)"', v) for v in params.values())
    assert set(ports) == {'O','I0','I1','S0','S1','CE0','CE1','IGNORE0','IGNORE1'}
    assert ports['CE0'] == ports['CE1'] == "1'b1"
    assert ports['IGNORE0'] == ports['IGNORE1'] == "1'b0"
    assert ports['S0'] == ports['S1']
    pin_rows = [line.split('\t') for line in Path(f'{tag}_pins.tsv').read_text().splitlines()]
    pins = {row[0]: row for row in pin_rows if row[0] != 'PROPERTY'}
    for name in ['I0','I1','S0','S1','O']:
        assert ports[name] == pins[name][2] and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', ports[name])
    nets = sorted({ports[k] for k in ['I0','I1','S0','O']})
    wrapper = 'module projected_mux(input I0,I1,S,output O);\n'
    wrapper += '\n'.join('wire '+n+';' for n in nets)+'\n'
    wrapper += f"assign {ports['I0']}=I0;\nassign {ports['I1']}=I1;\nassign {ports['S0']}=S;\nassign O={ports['O']};\n"
    wrapper += raw+'\nendmodule\n'
    cases = [('actual', wrapper, True),
             ('wrong_s0', wrapper.replace(".IS_S0_INVERTED(1'b1)", ".IS_S0_INVERTED(1'b0)"), False),
             ('wrong_s1', wrapper.replace('.INIT_OUT(0)', ".INIT_OUT(0), .IS_S1_INVERTED(1'b1)"), False),
             ('swapped_inputs', wrapper.replace(f"assign {ports['I0']}=I0;", f"assign {ports['I0']}=I1;").replace(f"assign {ports['I1']}=I1;", f"assign {ports['I1']}=I0;"), False)]
    for label, candidate, expected_pass in cases:
        assert expected_pass or candidate != wrapper
        source = out/f'{tag}_{label}.v'; source.write_text(candidate)
        binary = out/f'{tag}_{label}.vvp'
        with (out/f'{tag}_{label}_compile.log').open('w') as log:
            subprocess.run(['iverilog','-g2012','-s','tb','-s','glbl','-o',str(binary),str(out/'tb.v'),str(source),*models],stdout=log,stderr=subprocess.STDOUT,check=True,timeout=30)
        with (out/f'{tag}_{label}_simulation.log').open('w') as log:
            run = subprocess.run(['vvp',str(binary)],stdout=log,stderr=subprocess.STDOUT,timeout=30)
        observed = (out/f'{tag}_{label}_simulation.log').read_text()
        if expected_pass:
            assert run.returncode == 0 and 'PROJECTED_PARAMETERS_PASS S0=1 S1=0 ' in observed
            assert 'CLOCKMUX_VENDOR_FUNCTIONAL_PASS changes=256 ' in observed
        else:
            assert run.returncode != 0 and ('Projected parameter mismatch' in observed or 'Candidate failed stable selection' in observed)
        results.append({'fixture':tag,'case':label,'simulation_exit_code':run.returncode,'expected_pass':expected_pass})
(out/'scope.json').write_text(json.dumps({'status':'EXPORTED_INSTANCE_FUNCTIONAL_AND_ELABORATED_PARAMETERS_PASS','results':results,'switch_changes_per_fixture':256,'vendor_models_modified':False,'S1_value_from_actual_elaboration':0,'timing_backannotated':False,'metastability_simulated':False,'physical_clock_or_CDC_qualified':False,'hardware_access':False},indent=2)+'\n')
