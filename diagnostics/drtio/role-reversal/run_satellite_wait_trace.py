# SPDX-License-Identifier: LGPL-3.0-or-later
"""Instrument only own Vivado descendants with filtered wait syscalls."""
import json,os,pathlib,runpy,shutil
out=pathlib.Path(os.environ['BUILD_ARTIFACTS']);real=shutil.which('vivado')
if not real:raise RuntimeError('No real Vivado launcher')
root=pathlib.Path.cwd();shim=root/'.trace-bin';shim.mkdir(exist_ok=False)
shutil.copy2('vivado_trace_shim.py',shim/'vivado');(shim/'vivado').chmod(0o700)
os.environ['TRACE_REAL_VIVADO']=real
os.environ['PATH']=str(shim)+os.pathsep+os.environ['PATH']
(out/'trace-scope.json').write_text(json.dumps({'real_vivado':real,'filter':'futex,wait4,waitid,nanosleep,clock_nanosleep','scope':'Only descendants launched by existing900s observer; no read/write/exec/network payload trace','observer_seconds':900,'hardware_access':False},indent=2)+'\n')
runpy.run_path('diagnose_satellite_synthesis.py',run_name='__main__')
