# SPDX-License-Identifier: LGPL-3.0-or-later
"""Qualify private strace against a trivial own process, no Vivado."""
import hashlib,json,os,pathlib,subprocess
root=pathlib.Path.cwd();out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
cmd=['/lib64/ld-linux-x86-64.so.2','--library-path',str(root/'trace-libs'),str(root/'strace')]
v=subprocess.run(cmd+['--version'],capture_output=True,text=True,timeout=10)
p=subprocess.run(cmd+['-f','-o',str(out/'true.trace'),'/bin/true'],capture_output=True,text=True,timeout=10)
r={'version_exit':v.returncode,'version':v.stdout,'version_stderr':v.stderr,'trace_exit':p.returncode,'trace_stderr':p.stderr,'hardware_access':False,'vivado_started':False}
trace=out/'true.trace'
r['trace_present']=trace.is_file() and trace.stat().st_size>0
r['status']='PASS' if v.returncode==p.returncode==0 and r['trace_present'] and 'exited with 0' in trace.read_text() else 'FAIL'
(out/'qualification.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r));raise SystemExit(0 if r['status']=='PASS' else 1)
