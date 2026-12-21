# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finite functional simulation using unmodified bound AMD primitive models."""
import json
import os
from pathlib import Path
import subprocess
out = Path(os.environ['BUILD_ARTIFACTS'])
models = ['vendor/BUFGMUX.v', 'vendor/BUFGMUX_CTRL.v', 'vendor/BUFGCTRL.v', 'vendor/INV.v', 'vendor/glbl.v']
command = ['iverilog', '-g2012', '-s', 'tb', '-s', 'glbl', '-o', str(out/'clockmux.vvp'), 'tb.v', *models]
with (out/'compile.log').open('w') as log:
    subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True, timeout=30)
with (out/'simulation.log').open('w') as log:
    subprocess.run(['vvp', str(out/'clockmux.vvp')], stdout=log, stderr=subprocess.STDOUT, check=True, timeout=30)
text = (out/'simulation.log').read_text()
assert 'CLOCKMUX_VENDOR_FUNCTIONAL_PASS changes=256 ' in text
(out/'scope.json').write_text(json.dumps({'status': 'FINITE_VENDOR_FUNCTIONAL_SIM_PASS',
    'switch_changes': 256, 'model_sim_device': '7SERIES', 'vendor_models_modified': False,
    'timing_backannotated': False, 'metastability_simulated': False,
    'full_fixture_qualified': False, 'hardware_access': False}, indent=2)+'\n')
