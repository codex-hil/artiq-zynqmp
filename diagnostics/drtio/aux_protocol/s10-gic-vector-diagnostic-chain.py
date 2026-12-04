#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Private synthetic wrapper/owned-record composition; no production hook."""
import hashlib,json,os,pathlib,re,struct,subprocess
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[];bindings=json.loads((src/'bindings.json').read_text())
for name,digest in bindings.items():assert hashlib.sha256((src/name).read_bytes()).hexdigest()==digest
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
def run(cmd):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==0,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
def sections(raw):
 assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
 shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58);rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)];strings=raw[rows[names][4]:rows[names][4]+rows[names][5]]
 return {strings[r[0]:].split(b'\0',1)[0].decode():raw[r[4]:r[4]+r[5]] for r in rows if r[1]!=8}
production=sections((src/'production-wrapper.o').read_bytes())['.text.gfc_capture_wrapper']
original_words=struct.unpack('<12I',production)
assert original_words==(0xa9bf7bfd,0x910043e0,0xd53e4021,0xd53e4002,0xd53e5203,0xd53e6004,0xd53800a5,0xd5384246,0xd53b4227,0x94000000,0xa8c17bfd,0x14000000)
text=(src/'copy-asm_vectors.S').read_text();body=text.split('gfc_copy_capture_wrapper:\n')[1].split('.size gfc_copy_capture_wrapper,')[0]
registers=('ELR_EL3','SPSR_EL3','ESR_EL3','FAR_EL3','MPIDR_EL1','CurrentEL','DAIF')
for i,name in enumerate(registers,1):
 needle=f' mrs x{i}, {name}\n';assert body.count(needle)==1;body=body.replace(needle,f' ldr x{i}, gct_values+{8*(i-1)}\n')
body=body.replace('gfc_copy_capture_unbound','gct_synthetic_capture').replace('SynchronousInterrupt','gct_synthetic_prior')
assert 'mrs' not in body and 'gfc_' not in body
values=(0x1000c,0x3cd,0x96000010,0xf9010004,0x80000000,12,0x3c0)
head='/* SPDX-License-Identifier: MIT */\n.section .text.gct_synthetic_wrapper,"ax",%progbits\n.balign 4\n.global gct_synthetic_wrapper\n.type gct_synthetic_wrapper,%function\ngct_synthetic_wrapper:\n'
tail='.size gct_synthetic_wrapper,.-gct_synthetic_wrapper\n.section .rodata.gct_values,"a",%progbits\n.balign 8\ngct_values:\n'+''.join(' .quad '+hex(v)+'\n' for v in values)+'.section .note.GNU-stack,"",%progbits\n'
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage']
allowed={'gct_exercise','gct_return','gct_synthetic_capture','gct_fail','_start','check','words_unchanged','gct_validate_args','gct_synthetic_prior','gct_poison_seen','record_check','diagnostic_check','diagnostic_copy','grd_decode','main','gcr_build','extent','overlap','gct_synthetic_wrapper'}
runs=[];frames={}
for mode in ('enabled','default','zero','refused','alternating','consumer-off','bad-owned','bad-diagnostic','skip-poison','forced-assert'):
 mode_body=body;caller=(src/'gic_vector_capture_abi_test.S').read_text()
 poison=' mov x11,#0\n mov x12,#0xdead\n3:\n str x12,[x10,x11,lsl #3]\n add x11,x11,#1\n cmp x11,#22\n b.ne 3b\n bl gct_poison_seen\n'
 if mode=='skip-poison':poison=poison.replace(' str x12,[x10,x11,lsl #3]',' nop')
 assert caller.count(' add sp,sp,#176\n')==1
 caller=caller.replace(' add sp,sp,#176\n',poison+' add sp,sp,#176\n')
 defs=[] if mode=='default' else ['-DGCR_ENABLE_RAM_ONLY=0'] if mode=='zero' else ['-DGCR_ENABLE_RAM_ONLY=1']
 defs+=[] if mode=='default' else ['-DGRD_ENABLE_RAM_ONLY=0'] if mode in ('zero','consumer-off') else ['-DGRD_ENABLE_RAM_ONLY=1']
 if mode=='bad-diagnostic':defs+=['-DGCT_BAD_DIAGNOSTIC']
 if mode=='refused':defs+=['-DGCT_RECORD_REFUSAL']
 if mode=='alternating':defs+=['-DGCT_ALTERNATING_REFUSAL']
 if mode=='bad-owned':defs+=['-DGCT_BAD_OWNED']
 if mode=='forced-assert':defs+=['-DGCT_FORCE_FAILURE']
 wrapper=out/(mode+'-wrapper.S');wrapper.write_text(head+mode_body+tail)
 callfile=out/(mode+'-caller.S');callfile.write_text(caller)
 objects=[]
 for name,path in [('wrapper',wrapper),('caller',callfile),('check',src/'gic_vector_diagnostic_chain_test.c'),('record',src/'gic_capture_record_ram.c'),('diagnostic',src/'gic_record_diagnostic_ram.c')]:
  obj=out/(mode+'-'+name+'.o');run([str(prefix)+'-gcc',*common,*defs,'-c',str(path),'-o',str(obj)]);objects.append(str(obj))
  if name in ('check','record','diagnostic'):
   frame={}
   for line in (out/(mode+'-'+name+'.su')).read_text().splitlines():
    n,size,kind=line.split('\t');assert kind=='static';frame[n.rsplit(':',1)[-1]]=int(size)
   frames.setdefault(mode,{})[name]=frame
 if mode=='enabled':
  sec=sections(pathlib.Path(objects[0]).read_bytes());words=struct.unpack('<12I',sec['.text.gct_synthetic_wrapper']);assert len(sec['.text.gct_synthetic_wrapper'])==48
  assert sec['.rodata.gct_values']==struct.pack('<7Q',*values)
  for i in (0,1,9,10,11):assert words[i]==original_words[i]
  for i in range(2,9):assert words[i]&0xff00001f==0x58000000+(i-1)
 elf=out/(mode+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 nm=run([str(prefix)+'-nm','-S',str(elf)]);assert 'gfc_' not in nm
 functions={f[-1].split('.')[0] for line in nm.splitlines() if len(f:=line.split())>=4 and f[-2] in ('T','t')};assert functions<=allowed,functions-allowed
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis)
 ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins,re.M)
 # Branch-address text is not a register operand.
 for line in ins.splitlines():
  fields=line.split('//',1)[0].split(None,1)
  if len(fields)!=2:continue
  m,op=fields
  if m in ('b','bl') or m.startswith('b.'):continue
  if m in ('cbz','cbnz','tbz','tbnz','adr','adrp'):op=op.split(',')[0]
  op=re.sub(r'\b[0-9a-f]+\s+<[^>]+>','',op);assert not re.search(r'\b[qdsv][0-9]+\b',op)
 digest=hashlib.sha256(elf.read_bytes()).hexdigest();cmd=['qemu-aarch64','-cpu','cortex-a53',str(elf)];commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=15);(out/(mode+'.log')).write_text(cp.stdout+cp.stderr)
 assert not cp.stderr,(mode,cp.stderr)
 if mode in ('enabled','default','zero','refused','alternating','consumer-off'):assert cp.returncode==0 and cp.stdout=='GCT_DIAGNOSTIC_CHAIN_PASS64\n',(cp.returncode,cp.stdout)
 else:assert cp.returncode==99 and not cp.stdout,(mode,cp.returncode,cp.stdout)
 assert hashlib.sha256(elf.read_bytes()).hexdigest()==digest
 runs.append({'mode':mode,'exit_code':cp.returncode,'iterations':64 if mode in ('enabled','default','zero','refused','alternating','consumer-off') else 0,'elf_sha256':digest})
for name,digest in bindings.items():assert hashlib.sha256((src/name).read_bytes()).hexdigest()==digest
report={'status':'PRIVATE_SYNTHETIC_DIAGNOSTIC_CHAIN_PASS','iterations_per_positive_mode':64,'positive_modes':6,'negative_controls':4,'runs':runs,'c_frames_bytes':frames,'owned_record_bytes':328,'diagnostic_output_bytes':280,'wrapper_code_bytes':48,'wrapper_own_stack_bytes':16,'test_capture_own_stack_bytes':16,'test_exercise_save_bytes':272,'commands':commands,'bindings':bindings,'production_files_unchanged':True,'production_hook_defined':False,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'handler_installed':False,'limits':['Only private-name synthetic wrapper executes; seven privileged reads replaced by RAM literal loads','No actual EL3 context/capture/exception return/MMIO or production-hook implementation','272B exercise save is fake176B area plus96B caller preservation, not production vector budget','Borrowed fake frame deliberately poisoned before return; owned/stale-result behavior checked independently','ABI/record lifetime controls do not establish fault recoverability, capture identity or bus completion']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','iterations_per_positive_mode','positive_modes','negative_controls','c_frames_bytes')},indent=2))
