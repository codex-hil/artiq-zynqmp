#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Compare native C mock traces with independently executed Python readers."""
import argparse,hashlib,importlib.util,json,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
a.work.mkdir(parents=True,exist_ok=False)
source=Path(__file__).parent
s=importlib.util.spec_from_file_location('reader',source/'mock-gic-reader.py');r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
exe=a.work/'differential'
subprocess.run(['gcc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=undefined','-fno-sanitize-recover=all','-g',str(source/'gic_mock_differential.c'),'-o',str(exe)],check=True)
checks=0

def run(typer,seed,changed_view=2,changed_index=0):
 global checks
 # Independent Python model values, not replayed from C output.
 def value(phase,view,address):
  vi=('secure','nonsecure').index(view)
  word=(address ^ ((seed*0x9e3779b9)&0xffffffff) ^ (vi*0x10204081))&0xffffffff
  if address==r.v.DIST+4:word=typer
  if address in (r.v.CPU+4,r.v.CPU+0x14):word&=255
  if address in (r.v.CPU+8,r.v.CPU+0x1c):word&=7
  if typer==31 and address==r.v.DIST+0x17c:word&=0x0fffffff
  index=len(traces[(phase,view)])
  if phase=='after' and vi==changed_view and index==changed_index:word^=1
  traces[(phase,view)].append((address,word))
  return word
 traces={(phase,view):[] for phase in ('before','after') for view in ('secure','nonsecure')}
 try:
  data,result=r.mock_bookends(value,image_sha256='a'*64,context=lambda phase,view:{'current_el':3,'daif':seed<<8})
  accepted=True
  assert not result['hardware_admitted'] and not result['runtime_admitted']
 except ValueError:accepted=False
 cp=subprocess.run([str(exe),str(typer),str(seed),str(changed_view),str(changed_index)],capture_output=True,text=True,timeout=10)
 assert not cp.stderr,cp.stderr
 assert cp.returncode in (0,2,3),cp.returncode
 assert (cp.returncode==0)==accepted,(typer,seed,changed_view,changed_index)
 if cp.returncode!=3:
  actual={k:[] for k in traces};contexts=[]
  for line in cp.stdout.splitlines():
   fields=line.split()
   if fields[0]=='WORD':
    phase,view,address,word=map(int,fields[1:]);actual[(('before','after')[phase],('secure','nonsecure')[view])].append((address,word))
   elif fields[0]=='CONTEXT':contexts.append(tuple(map(int,fields[1:])))
  assert actual==traces,'C/Python address order or word value mismatch'
  assert contexts==[(phase,view,0,3,seed<<8) for phase in range(2) for view in range(2)]
 checks+=1

for typer in range(32):
 for seed in (1,173):run(typer,seed)
# Change every returned word, in either bank, at smallest/retained/max geometry.
for typer in (0,6,31):
 count=len(r.v.addresses(r.v.irq_count(typer)))
 for view in range(2):
  for index in range(count):run(typer,173,view,index)
# Deliberate address/order defects must be caught by the differential oracle.
original_exe=exe
mutants=[]
header=(source/'gic_observer_mock.h').read_text()
for name,old,new in [('priority-offset','0x400,0x800','0x404,0x800'),('cpu-order','{0,4,8,0x1c,0x14}','{4,0,8,0x1c,0x14}')]:
 assert header.count(old)==1
 folder=a.work/name;folder.mkdir()
 (folder/'gic_observer_mock.h').write_text(header.replace(old,new))
 (folder/'gic_mock_differential.c').write_bytes((source/'gic_mock_differential.c').read_bytes())
 exe=folder/'mutant'
 subprocess.run(['gcc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=undefined','-fno-sanitize-recover=all',str(folder/'gic_mock_differential.c'),'-o',str(exe)],check=True)
 try:run(0,1)
 except AssertionError:mutants.append(name)
 else:raise AssertionError('Differential oracle accepted '+name)
exe=original_exe
report={'mutants_refused':mutants,'status':'NATIVE_C_PYTHON_MOCK_DIFFERENTIAL_PASS','checks':checks,'hardware_accessed':False,'runtime_admitted':False,'scope':'Exact callback address/order/value/context comparison; all32 geometries,2 seeds; every after-sample word mutation at32/224/1020 slots in both views refused','limitations':['Host mock callbacks only, no IRQ or real bank access','C bookend comparison exists only in test harness, no deployed collector','Matching bookends do not exclude ABA or authenticate contexts'],'bindings':[{'path':str(source/name),'sha256':hashlib.sha256((source/name).read_bytes()).hexdigest()} for name in ('gic_observer_mock.h','gic_mock_differential.c','mock-gic-reader.py','validate-gic-snapshot.py','test-gic-mock-differential.py')]}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(report,indent=2)+'\n');print('PASS',checks)
