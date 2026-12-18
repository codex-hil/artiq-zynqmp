# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read only runtime/library metadata; no license environment or hardware access."""
import hashlib,json,os,pathlib,shutil,subprocess
out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
def meta(p):
 p=pathlib.Path(p)
 if not p.is_file(): return {'path':str(p),'exists':False}
 return {'path':str(p),'resolved':str(p.resolve()),'size':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
r={'os_release':pathlib.Path('/etc/os-release').read_text(),'vivado_launcher':meta(shutil.which('vivado') or '/missing-vivado'),'LD_PRELOAD':os.environ.get('LD_PRELOAD',''),'libraries':[meta(p) for p in ['/lib/x86_64-linux-gnu/libudev.so.1','/lib/x86_64-linux-gnu/libc.so.6','/usr/lib/x86_64-linux-gnu/libstdc++.so.6']],'hardware_access':False,'vivado_started':False}
launcher=pathlib.Path(shutil.which('vivado') or '/missing-vivado').resolve()
roots=[launcher.parent.parent,pathlib.Path('/opt/amd/Vivado/2025.2'),pathlib.Path('/opt/amd/2025.2/Vivado')]
r['binary_checks']=[]
for root in dict.fromkeys(roots):
 binary=root/'bin/unwrapped/lnx64.o/vivado'
 if binary.is_file():
  row=meta(binary)
  q=subprocess.run(['ldd',str(binary)],capture_output=True,text=True,timeout=10)
  row.update(ldd=q.stdout,ldd_stderr=q.stderr,ldd_exit=q.returncode);r['binary_checks'].append(row)
(out/'runtime-metadata.json').write_text(json.dumps(r,indent=2)+'\n')
print('RUNTIME_METADATA_CAPTURED_NO_VIVADO_NO_HARDWARE')
