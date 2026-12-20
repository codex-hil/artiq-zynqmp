# SPDX-License-Identifier: LGPL-3.0-or-later
"""Isolated comparison removing only runner-forced math threading variables."""
import json,os,pathlib,runpy
keys=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')
before={k:os.environ.pop(k,None) for k in keys}
(pathlib.Path(os.environ['BUILD_ARTIFACTS'])/'thread-env-comparison.json').write_text(json.dumps({'removed':before,'scope':'Own child environment only; shared runner unchanged'},indent=2)+'\n')
runpy.run_path('diagnose_satellite_synthesis.py',run_name='__main__')
