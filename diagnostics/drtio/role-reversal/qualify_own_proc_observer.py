# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read only own launched child's proc diagnostics, no ptrace or other PIDs."""
import json,os,pathlib,subprocess,sys,time
out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
child=subprocess.Popen([sys.executable,'-c','import time; time.sleep(20)'])
r={'hardware_access':False,'ptrace_used':False,'vivado_started':False,'reads':{}}
try:
 time.sleep(.2)
 for name in ['syscall','maps','limits','stack','wchan']:
  p=pathlib.Path('/proc')/str(child.pid)/name
  try:
   data=p.read_text();(out/('own-child-'+name+'.txt')).write_text(data)
   r['reads'][name]={'readable':True,'bytes':len(data)}
  except OSError as e:r['reads'][name]={'readable':False,'errno':e.errno}
 r['status']='PASS_SYSCALL_MAPS' if all(r['reads'][n]['readable'] for n in ['syscall','maps','wchan']) else 'UNAVAILABLE'
finally:
 child.terminate();child.wait(timeout=5)
(out/'proc-read-qualification.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
