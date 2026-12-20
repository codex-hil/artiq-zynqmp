# SPDX-License-Identifier: LGPL-3.0-or-later
"""One-variable comparison: private job-local disk TMPDIR, same synthesis."""
import json,os,pathlib,runpy
out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
tmp=out/'private-tmp'
tmp.mkdir(exist_ok=False)
old=os.environ.get('TMPDIR')
os.environ['TMPDIR']=str(tmp.resolve())
s=os.statvfs(tmp)
(out/'tmpdir-comparison.json').write_text(json.dumps({'previous_TMPDIR':old,'TMPDIR':str(tmp.resolve()),'total_bytes':s.f_blocks*s.f_frsize,'available_bytes':s.f_bavail*s.f_frsize,'scope':'Own job only; no shared runtime configuration changed'},indent=2)+'\n')
runpy.run_path('diagnose_satellite_synthesis.py',run_name='__main__')
