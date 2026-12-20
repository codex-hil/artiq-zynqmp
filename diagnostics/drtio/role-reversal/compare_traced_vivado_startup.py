# SPDX-License-Identifier: LGPL-3.0-or-later
"""Paired startup-only comparison; do not dump process environment/crash secrets."""
import hashlib,json,os,pathlib,re,shutil,subprocess
root=pathlib.Path.cwd();out=pathlib.Path(os.environ['BUILD_ARTIFACTS']);real=shutil.which('vivado')
base=[real,'-mode','batch','-nojournal','-source',str(root/'startup.tcl')]
tracer=['/lib64/ld-linux-x86-64.so.2','--library-path',str(root/'trace-libs'),str(root/'strace'),'-f','-ttt','-T','-e','trace=futex,wait4,waitid,nanosleep,clock_nanosleep','-o',str(out/'startup-waits.log'),'--']
r={'hardware_access':False,'project_created':False,'synthesis_started':False,'runs':[]}
for label,prefix in [('control',[]),('traced',tracer)]:
 work=root/label;work.mkdir()
 with (out/(label+'-console.log')).open('w') as f:
  try:
   p=subprocess.run(prefix+base+['-log',str(out/(label+'-vivado.log'))],cwd=work,stdout=f,stderr=subprocess.STDOUT,timeout=60)
   row={'label':label,'exit_code':p.returncode}
  except subprocess.TimeoutExpired:row={'label':label,'timeout':True}
 crashes=[]
 for p in work.glob('hs_err_pid*.log'):
  data=p.read_bytes();text=data.decode(errors='replace')
  # Only bounded native-address frames; never copy arbitrary environment sections.
  frames=[line[:500] for line in text.splitlines() if re.match(r'^\s*(?:\[?0x[0-9a-fA-F]+|#\d+\s+0x)',line)][:80]
  crashes.append({'filename':p.name,'size':len(data),'sha256':hashlib.sha256(data).hexdigest(),'native_address_frames':frames,'raw_exported':False})
 row['crash_summaries']=crashes;r['runs'].append(row)
r['status']='DIAGNOSTIC_RECEIPTS_ONLY'
(out/'startup-comparison.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
