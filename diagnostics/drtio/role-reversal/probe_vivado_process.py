# SPDX-License-Identifier: LGPL-3.0-or-later
"""Bounded Vivado startup diagnostics, no synthesis or hardware access."""
import json,os,pathlib,subprocess
out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
r={}
for name in ['/dev/shm','/tmp','/work']:
 s=os.statvfs(name)
 r[name]={'total_bytes':s.f_blocks*s.f_frsize,'available_bytes':s.f_bavail*s.f_frsize}
r['hardware_access']=False
(out/'filesystem-limits.json').write_text(json.dumps(r,indent=2)+'\n')
p=subprocess.run(['vivado','-mode','batch','-nojournal','-log',str(out/'vivado.log'),'-source','probe.tcl'],timeout=90)
raise SystemExit(p.returncode)
