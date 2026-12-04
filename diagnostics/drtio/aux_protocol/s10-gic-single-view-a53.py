#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Independent trace + native sanitizers + A53 Linux-user qualification, no HW."""
import hashlib,json,os,pathlib,re,subprocess
from gic_single_view_model import plan
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
def run(cmd,expected=0):
 commands.append(cmd)
 cp=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 assert cp.returncode==expected,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
native=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror']
run(native+['-fsanitize=address,undefined','-fno-omit-frame-pointer','test_gic_single_view_ram.c','-o',str(out/'native')])
log=run([str(out/'native')]);assert log=='PASS 6869 cases\n';(out/'native.log').write_text(log)
run(native+['-DGSV_TRACE','test_gic_single_view_ram.c','-o',str(out/'trace')])
trace=run([str(out/'trace')]);(out/'trace.log').write_text(trace)
actual={};total=0
for line in trace.splitlines():
 if line.startswith('PASS'):continue
 fields=line.split();kind=fields[0];nums=list(map(int,fields[1:]));typer,view,b=nums[:3]
 if kind=='C':item=(b,'context','end' if nums[3] else 'begin',None)
 else:item=(b,'read',('geometry-begin','payload','geometry-end')[nums[3]],nums[4])
 actual.setdefault((typer,view),[]).append(item);total+=1
assert len(actual)==64
for (typer,view),operations in actual.items():
 expected=[(('before','after').index(op.bookend),op.kind,'payload' if op.role=='alias-payload' else op.role,op.address) for op in plan(('secure','nonsecure')[view],typer)]
 assert operations==expected,(typer,view)
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
gcc=str(prefix)+'-gcc';(out/'compiler.txt').write_text(run([gcc,'--version']))
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage','-I'+str(src)]
frames={};runs=[];hashes={};owners={}
allowed={'gsv_arm','gsv_step','gsv_peek','gsv_address','gsv_fail','gsv_context_equal','reset_owner','enter','context','read_word','run','main','gic_test_check','memset','gic_test_pass'}
for mode,defs in [('enabled',[]),('negative',['-DGSV_FORCE_FAILURE'])]:
 objects=[]
 for unit in ('test_gic_single_view_ram','gic_single_view_a53_support'):
  obj=out/(mode+'-'+unit+'.o');run([gcc,*common,'-DGSV_TEST_A53',*defs,'-c',str(src/(unit+'.c')),'-o',str(obj)]);objects.append(str(obj))
 elf=out/(mode+'.elf');run([gcc,'-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis)
 ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins,re.M)
 assert not re.search(r'\b[qdsv][0-9]+\b',ins)
 symbols=run([str(prefix)+'-nm','-S',str(elf)]);(out/(mode+'.nm')).write_text(symbols)
 functions={line.split()[-1].split('.')[0] for line in symbols.splitlines() if len(line.split())>=4 and line.split()[-2] in ('T','t')}
 assert functions<=allowed|{'_start'},functions-allowed
 frame={}
 for unit in ('test_gic_single_view_ram','gic_single_view_a53_support'):
  for line in (out/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
 frames[mode]=frame
 assert frame['gsv_step']<=256 and frame['gsv_arm']<=64 and frame['gsv_peek']<=64
 row=next(line.split() for line in symbols.splitlines() if line.endswith(' gsv_owner'));owners[mode]=int(row[1],16)
 hashes[mode]=hashlib.sha256(elf.read_bytes()).hexdigest()
 log=run(['qemu-aarch64','-cpu','cortex-a53',str(elf)],99 if mode=='negative' else 0)
 (out/(mode+'.log')).write_text(log)
 assert ('PASS' not in log) if mode=='negative' else log=='GIC_SINGLE_VIEW_RAM_A53_PASS\n'
 runs.append({'mode':mode,'exit_code':99 if mode=='negative' else 0})
for mode,defs in [('default',[]),('zero',['-DGSV_ENABLE_RAM_ONLY=0'])]:
 obj=out/(mode+'.o');run([gcc,*common,*defs,'-c','gic_single_view_ram.c','-o',str(obj)])
 symbols=run([str(prefix)+'-nm','-S',str(obj)]);assert not run([str(prefix)+'-nm','-u',str(obj)]).strip()
 assert not any(line.split()[-2] in ('b','B','d','D') for line in symbols.splitlines() if len(line.split())>=3)
 run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',str(obj),str(out/(mode+'.text'))])
 (out/(mode+'.nm')).write_text(symbols)
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
report={'status':'TRACE_NATIVE_A53_RAM_PASS','trace_groups':len(actual),'trace_operations':total,'native_cases':6869,'a53_cases':6869,'runs':runs,'frames_bytes':frames,'private_owner_bytes':owners,'elf_sha256':hashes,'default_zero_text_identical':True,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'limits':['Linux-user RAM harness; no real service/IRQ/MMIO execution','Own frames only, callbacks/recursion/harness excluded from any production aggregate claim','Sorted callback trace uses same payload set; no authenticated security bank/context or time bound']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','trace_groups','trace_operations','native_cases','a53_cases','frames_bytes','private_owner_bytes')},indent=2))
