#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Research virtual snapshot regression only, no generated code execution."""
import json,os,pathlib,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'])
cp=subprocess.run(['python3','test_gic_saved_frame_model.py'],capture_output=True,text=True,timeout=60)
(out/'test.log').write_text(cp.stdout+cp.stderr)
assert cp.returncode==0 and not cp.stderr,(cp.returncode,cp.stdout,cp.stderr)
r=json.loads(cp.stdout);assert r['status']=='PASS' and r['cases']==r['modeled_edits']+r['delegated']
r.update(hardware_accessed=False,runtime_admitted=False,handler_installed=False,executed_generated_code=False)
(out/'report.json').write_text(json.dumps(r,indent=2)+'\n');print(cp.stdout,end='')
