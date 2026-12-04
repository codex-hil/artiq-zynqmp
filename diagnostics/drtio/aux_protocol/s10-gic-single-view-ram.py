#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Native RAM-only qualification; no hardware or deployment."""
import json,os,pathlib,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'])
commands=[]
def run(cmd):
 commands.append(cmd)
 return subprocess.check_output(cmd,stderr=subprocess.STDOUT,text=True)
flags=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror']
log=run(flags+['-fsanitize=address,undefined','-fno-omit-frame-pointer','test_gic_single_view_ram.c','-o',str(out/'test')])
log+=run([str(out/'test')])
for label,defs in [('default',[]),('zero',['-DGSV_ENABLE_RAM_ONLY=0'])]:
 obj=str(out/(label+'.o'))
 run(flags+defs+['-c','gic_single_view_ram.c','-o',obj])
 symbols=run(['nm','-S',obj]);undefined=run(['nm','-u',obj])
 assert not undefined.strip()
 assert not any(line.split()[-2] in ('b','B','d','D') for line in symbols.splitlines() if len(line.split())>=3)
 (out/(label+'.nm')).write_text(symbols)
(out/'test.log').write_text(log)
(out/'report.json').write_text(json.dumps({'status':'PASS','test_output':log,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False},indent=2)+'\n')
print(log)
