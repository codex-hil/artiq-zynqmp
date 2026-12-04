# SPDX-License-Identifier: LGPL-3.0-or-later
import os,subprocess,pathlib,json
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'])
for mode in ['enabled','forced-failure']:
    env=dict(os.environ)
    if mode=='forced-failure':env['GPM_FORCE_FAILURE']='1'
    p=subprocess.run(['python3','test_gic_publication_model.py'],env=env,capture_output=True,text=True,timeout=60)
    (out/(mode+'.stdout')).write_text(p.stdout);(out/(mode+'.stderr')).write_text(p.stderr)
    if mode=='enabled':assert p.returncode==0,p.stderr
    else:assert p.returncode!=0 and not p.stdout and 'AssertionError' in p.stderr
r=json.loads((out/'model-report.json').read_text());r['forced_failure_refused']=True
(out/'report.json').write_text(json.dumps(r,indent=2)+'\n')
