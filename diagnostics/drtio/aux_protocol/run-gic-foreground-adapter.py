#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Fresh-process tests for the private single-use RAM adapter; no devices."""
import argparse,hashlib,json,re,subprocess,resource
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.work.mkdir(parents=True,exist_ok=False)
source=Path(__file__).parent
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
names=('gic_observer_mock.h','gic_observer_cursor_mock.h','gic_foreground_ram_adapter.h','gic_foreground_ram_adapter.c','test_gic_foreground_ram_adapter.c')
for name in names:(a.work/name).write_bytes((source/name).read_bytes())
runs=[];sizes={}
for mode,defs in (('disabled',[]),('enabled',['-DGOA_ENABLE_RAM_ONLY=1'])):
 obj=a.work/(mode+'.o');exe=a.work/mode
 common=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror']
 subprocess.run([*common,*defs,'-c',str(a.work/'gic_foreground_ram_adapter.c'),'-o',str(obj)],check=True)
 nm=subprocess.check_output(['nm','-S',str(obj)],text=True)
 (a.work/(mode+'.nm')).write_text(nm)
 if mode=='disabled':assert not re.search(r'\b[bB]\b',nm) and not re.search(r'\bU\b',nm),nm
 else:
  assert re.search(r'\b[b]\s+owner$',nm,re.M),nm
  assert not re.search(r'\b[B]\s+owner$',nm,re.M),'owner must stay private'
 subprocess.run([*common,*defs,'-fsanitize=address,undefined',str(a.work/'gic_foreground_ram_adapter.c'),str(a.work/'test_gic_foreground_ram_adapter.c'),'-o',str(exe)],check=True)
 for case in range(10):
  cp=subprocess.run([str(exe),str(case)],capture_output=True,text=True,timeout=10)
  (a.work/(mode+'-'+str(case)+'.log')).write_text(cp.stdout+cp.stderr)
  assert cp.returncode==0 and cp.stdout.startswith('PASS adapter_case=') and not cp.stderr,(mode,case,cp.returncode,cp.stderr)
  runs.append({'mode':mode,'case':case,'result':cp.stdout.strip()})
mutants=[]
original=(source/'gic_foreground_ram_adapter.c').read_text()
for label,old,new in (
 ('repeat-arm','if(owner.phase!=GOC_NEW)return GOA_ALREADY_ARMED;','/* deliberately missing repeat-arm guard */'),
 ('withdrawal-status','return owner.staging.valid?GOA_READY:GOA_WITHDRAWN;','return GOA_READY;'),
 ('early-publication','return goc_publish(&owner,worker_blocked);','(void)worker_blocked;return &owner.staging;')):
 assert original.count(old)==1
 folder=a.work/label;folder.mkdir()
 for name in names:(folder/name).write_bytes((source/name).read_bytes())
 (folder/'gic_foreground_ram_adapter.c').write_text(original.replace(old,new))
 exe=folder/'negative'
 subprocess.run(['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror','-DGOA_ENABLE_RAM_ONLY=1',str(folder/'gic_foreground_ram_adapter.c'),str(folder/'test_gic_foreground_ram_adapter.c'),'-o',str(exe)],check=True)
 cp=subprocess.run([str(exe),'0'],capture_output=True,text=True,timeout=10)
 (folder/'negative.log').write_text(cp.stdout+cp.stderr)
 assert cp.returncode!=0 and 'PASS' not in cp.stdout,('unsafe mutant accepted',label)
 mutants.append(label)
r={'mutants_refused':mutants,'status':'NATIVE_PRIVATE_RAM_ADAPTER_20_FRESH_PROCESS_CASES_PASS','runs':runs,'hardware_accessed':False,'runtime_admitted':False,'default_off_bss_and_undefined_symbols':0,'bindings':[{'path':str(source/name),'sha256':hashlib.sha256((source/name).read_bytes()).hexdigest()} for name in names],'limits':['Native ASan/UBSan RAM callbacks only, not A53 codegen or physical timing','Fresh process per independent test; product module has no reset/rearm API','Private owner plus recursion refusal is not an IRQ/thread lock','Returned pointer requires fresh peek before use; no revocation of copied data','No retained source change, loop hook binding, live backend or deployment']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
