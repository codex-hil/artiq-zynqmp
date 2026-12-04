# SPDX-License-Identifier: LGPL-3.0-or-later
import os,json,pathlib,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'])
# Parser now exports actual metadata/neighbors; retain its original regression.
p=subprocess.run(['python3','test_gic_slot_elf_layout.py'],capture_output=True,text=True,timeout=60)
(out/'parser-regression.stdout').write_text(p.stdout);(out/'parser-regression.stderr').write_text(p.stderr);assert p.returncode==0,p.stderr
for mode in ['enabled','negative']:
 env=dict(os.environ)
 if mode=='negative':env['GSC_FORCE_FAILURE']='1'
 p=subprocess.run(['python3','test_gic_slot_layout_composition.py'],env=env,capture_output=True,text=True,timeout=60)
 (out/(mode+'.stdout')).write_text(p.stdout);(out/(mode+'.stderr')).write_text(p.stderr)
 if mode=='enabled':assert p.returncode==0,p.stderr
 else:assert p.returncode!=0 and not p.stdout and 'AssertionError' in p.stderr
r=json.loads((out/'composition-report.json').read_text());r['forced_failure_refused']=True;r['parser_regression_controls']=json.loads((out/'parser-regression.stdout').read_text())['controls']
(out/'report.json').write_text(json.dumps(r,indent=2)+'\n')
