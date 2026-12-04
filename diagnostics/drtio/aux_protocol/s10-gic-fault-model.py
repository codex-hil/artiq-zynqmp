#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""S10 research software model tests, not exception/MMIO execution."""
import json,os,pathlib,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'])
cp=subprocess.run(['python3','test_gic_fault_admission_model.py'],capture_output=True,text=True,timeout=60)
(out/'test.log').write_text(cp.stdout+cp.stderr)
assert cp.returncode==0 and not cp.stderr,(cp.returncode,cp.stdout,cp.stderr)
assert cp.stdout.startswith('PASS ')
report={'status':'SYNTHETIC_FAULT_DECLARATION_MODEL_PASS','cases':int(cp.stdout.split()[1]),'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'recovery_performed':False,'limits':['No handler, instruction/ESR capture, MMIO or fault injection','Matching synthetic labels cannot authenticate recovery safety','All ambiguous/unrelated inputs delegated; delegation is a decision label, not an installed handler']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(cp.stdout,end='')
