#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""A53 Linux-user owned-record ABI/lifetime tests only, no hardware capture."""
import hashlib,json,os,pathlib,re,struct,subprocess
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
def run(cmd,expected=0):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==expected,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
def ins(dis):return '\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
def has_fp(instructions):
 for line in instructions.splitlines():
  fields=line.split('//',1)[0].split(None,1)
  if len(fields)!=2:continue
  m,op=fields
  if m in ('b','bl') or m.startswith('b.'):continue
  if m in ('cbz','cbnz','tbz','tbnz','adr','adrp'):op=op.split(',')[0]
  op=re.sub(r'\b[0-9a-f]+\s+<[^>]+>','',op)
  if re.search(r'\b[qdsv][0-9]+\b',op):return True
 return False
assert not has_fp('b d0 <label>') and has_fp('fmov d0, x0')
def allocated(raw,address,n):
 assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
 shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)];r=next(r for r in rows if r[1]!=8 and r[2]&2 and r[3]<=address and address+n<=r[3]+r[5]);return raw[r[4]+address-r[3]:r[4]+address-r[3]+n]
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage','-I'+str(src)]
units=('gic_capture_record_ram','test_gic_capture_record_ram','gic_capture_record_a53_support')
allowed={'gcr_build','extent','overlap','record_ok','reject','main','call6','gcr_a53_check','memset','memcpy','memcmp','mmap','mprotect','munmap','malloc','free','sysconf','puts','gcr_a53_pass','gcr_a53_entry','_start'}
frames={};runs=[];layouts={}
for mode,defs in [('enabled',['-DGCR_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGCR_ENABLE_RAM_ONLY=0']),('negative',['-DGCR_ENABLE_RAM_ONLY=1','-DGCR_FORCE_FAILURE'])]:
 objects=[];frames[mode]={}
 for unit in units:
  obj=out/(mode+'-'+unit+'.o');run([str(prefix)+'-gcc',*common,'-DGCR_TEST_A53',*defs,'-c',str(src/(unit+'.c')),'-o',str(obj)]);objects.append(str(obj));frame={}
  for line in (out/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
  frames[mode][unit]=frame
 nm=run([str(prefix)+'-nm','-S',objects[0]]);(out/(mode+'-module.nm')).write_text(nm)
 assert not run([str(prefix)+'-nm','-u',objects[0]]).strip()
 assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
 module_dis=run([str(prefix)+'-objdump','-d',objects[0]]);(out/(mode+'-module.dis')).write_text(module_dis);instruction=ins(module_dis)
 assert not has_fp(instruction) and not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|blr)\b',instruction,re.M)
 run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',objects[0],str(out/(mode+'.text'))])
 elf=out/(mode+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 nm=run([str(prefix)+'-nm','-S',str(elf)]);(out/(mode+'.nm')).write_text(nm)
 functions={f[-1].split('.')[0] for line in nm.splitlines() if len(f:=line.split())>=4 and f[-2] in ('T','t')};assert functions<=allowed,functions-allowed
 assert 'gfc_' not in nm
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis);instruction=ins(dis)
 assert not has_fp(instruction) and not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',instruction,re.M)
 raw=elf.read_bytes();address=int(next(line.split()[0] for line in nm.splitlines() if line.endswith(' gcr_a53_layout')),16)
 layout=struct.unpack('<26I',allocated(raw,address,104));assert layout==(328,8,56,8,176,232,264,272,284,288,292,296,300,304,308,312,316,320,324,0,8,16,24,32,40,48),layout;layouts[mode]=layout
 digest=hashlib.sha256(raw).hexdigest();log=run(['qemu-aarch64','-cpu','cortex-a53',str(elf)],99 if mode=='negative' else 0);(out/(mode+'.log')).write_text(log)
 if mode=='negative':assert 'PASS' not in log and not log
 else:assert log==('GCR_A53_PASS2527\n' if mode=='enabled' else 'PASS disabled no access\n'),log
 assert hashlib.sha256(elf.read_bytes()).hexdigest()==digest
 runs.append({'mode':mode,'exit_code':99 if mode=='negative' else 0,'controls':2527 if mode=='enabled' else 0,'elf_sha256':digest})
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
report={'status':'A53_OWNED_CAPTURE_RECORD_RAM_ABI_PASS','controls':2527,'runs':runs,'frames_bytes':frames,'layouts':layouts,'disabled_zero_text_identical':True,'module_has_no_bss_or_undefined_symbols':True,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'recovery_performed':False,'handler_installed':False,'production_hook_defined':False,'limits':['A53 Linux-user synthetic RAM copy only; test syscall support not firmware','Static frames reported per unit including parts; not production aggregate/bus-time bound','No actual privileged capture, borrowed-frame reference, exception return or MMIO execution']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','controls','frames_bytes')},indent=2))
