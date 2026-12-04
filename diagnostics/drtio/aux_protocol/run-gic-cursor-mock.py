#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Native RAM-only cursor controls and deliberate guard/budget mutants."""
import argparse,hashlib,json,os,resource,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.work.mkdir(parents=True,exist_ok=False)
source=Path(__file__).parent
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
names=('gic_observer_mock.h','gic_observer_cursor_mock.h','test_gic_observer_cursor_mock.c')
for name in names:(a.work/name).write_bytes((source/name).read_bytes())
def run(folder,mode,sanitizers):
 exe=folder/mode;flags=['-DGOC_ENABLE_MOCK_ONLY'] if mode!='disabled' else []
 subprocess.run(['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror',*sanitizers,*flags,str(folder/'test_gic_observer_cursor_mock.c'),'-o',str(exe)],check=True)
 cp=subprocess.run([str(exe)],capture_output=True,text=True,timeout=60)
 (folder/(mode+'.log')).write_text(cp.stdout+cp.stderr)
 return cp
outputs={}
for mode in ('disabled','enabled'):
 cp=run(a.work,mode,['-fsanitize=address,undefined']);assert cp.returncode==0 and cp.stdout.startswith('PASS cursor_checks=') and not cp.stderr,(mode,cp.returncode,cp.stderr)
 outputs[mode]=cp.stdout.strip()
mutants=[]
header=(source/'gic_observer_cursor_mock.h').read_text()
changes=[('clear-budget','#define GOC_CLEAR_BUDGET 64u','#define GOC_CLEAR_BUDGET 128u'),('priority-address','0x400,0x800','0x404,0x800'),('stale-publication','if(worker_blocked)c->staging.valid=0;','if(worker_blocked)(void)0;')]
for label,old,new in changes:
 assert header.count(old)==1
 folder=a.work/label;folder.mkdir()
 for name in names:(folder/name).write_bytes((source/name).read_bytes())
 (folder/'gic_observer_cursor_mock.h').write_text(header.replace(old,new))
 cp=run(folder,'mutant',[])
 # Budget mutant changes the declaration as well; test hard contract is64B.
 assert cp.returncode!=0 and 'PASS' not in cp.stdout,('unsafe mutant accepted',label)
 mutants.append(label)
r={'status':'NATIVE_CURSOR_ASAN_UBSAN_AND_MUTANTS_PASS','outputs':outputs,'mutants_refused':mutants,'hardware_accessed':False,'runtime_admitted':False,'bindings':[{'path':str(source/name),'sha256':hashlib.sha256((source/name).read_bytes()).hexdigest()} for name in names],'limits':['RAM-only ordinary foreground callbacks; one callback or <=64B clear per eligible turn','Sentinels show test ordering, not physical network latency or worker quiescence','Recursion flag is not an IRQ/thread lock; callback wall time/side effects uncontained','Private staging survives errors but valid remains revoked; exported pointers require fresh publish check','No firmware integration, GIC backend or physical observation']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status']);print(json.dumps(outputs))
