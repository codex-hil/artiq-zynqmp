#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Separate A53 diagnostic consumer tests; no production hook or hardware."""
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
binding=json.loads((src/'publication-binding.json').read_text())
assert hashlib.sha256((src/'publication-vectors.h').read_bytes()).hexdigest()==binding['header_sha256']
text=(src/'gic_capture_record_a53_support.c').read_text().replace('#include "gic_capture_record_ram.h"','#include "gic_publication_ram.h"')
start=text.index('const uint32_t gcr_a53_layout[]=');end=text.index('\nstatic long call6',start)
text=text[:start]+"const uint32_t gcr_a53_layout[]={sizeof(struct gpr_slot),_Alignof(struct gpr_slot),offsetof(struct gpr_slot,state),offsetof(struct gpr_slot,owner),offsetof(struct gpr_slot,record),sizeof(struct grd_view),_Alignof(struct grd_view),GPR_EMPTY,GPR_WRITING,GPR_READY,GPR_TAKEN,GPR_FAILED,GPR_DISABLED,GPR_INVALID,GPR_REFUSED,GPR_BEGUN,GPR_CAPTURE_FAILED,GPR_PUBLISHED_UNVERIFIED,GPR_TAKEN_UNVERIFIED};"+text[end:]
text=text.replace('assert(cases==2527);puts("GCR_A53_PASS2527");','assert(cases==7210);puts("GPR_A53_PASS7210");')
(out/'publication-support.c').write_text(text)
frames={};runs=[]
allowed={'gpr_begin','gpr_fail','gpr_finish','gpr_take','slot_ok','known','extent','overlaps','grd_decode','gcr_build','overlap','record','output_check','main','call6','gcr_a53_check','memset','memcpy','memcmp','mmap','mprotect','munmap','malloc','free','sysconf','puts','gcr_a53_pass','gcr_a53_entry','_start'}
modes=[('enabled',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGPR_ENABLE_RAM_ONLY=0']),('constructor-off',['-DGPR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1']),('consumer-off',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1']),('negative',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1','-DGPR_FORCE_FAILURE'])]
for mode,defs in modes:
 objects=[];frames[mode]={}
 for unit,path in [('publication',src/'gic_publication_ram.c'),('record',src/'gic_capture_record_ram.c'),('diagnostic',src/'gic_record_diagnostic_ram.c'),('test',src/'test_gic_publication_ram.c'),('support',out/'publication-support.c')]:
  obj=out/(mode+'-'+unit+'.o');run([str(prefix)+'-gcc',*common,'-Wno-unused-function','-Wno-unused-variable','-DGPR_TEST_A53',*defs,'-c',str(path),'-o',str(obj)]);objects.append(str(obj));frame={}
  for line in obj.with_suffix('.su').read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
  frames[mode][unit]=frame
 nm=run([str(prefix)+'-nm','-S',objects[0]]);(out/(mode+'-module.nm')).write_text(nm)
 undefined={line.split()[-1] for line in run([str(prefix)+'-nm','-u',objects[0]]).splitlines() if line.strip()};assert undefined<= {'gcr_build','grd_decode'},undefined
 assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
 dis=run([str(prefix)+'-objdump','-d',objects[0]]);(out/(mode+'-module.dis')).write_text(dis)
 assert not has_fp(ins(dis)) and not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|blr)\b',ins(dis),re.M)
 run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',objects[0],str(out/(mode+'.text'))])
 elf=out/(mode+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 nm=run([str(prefix)+'-nm','-S',str(elf)]);(out/(mode+'.nm')).write_text(nm)
 funcs={f[-1].split('.')[0] for line in nm.splitlines() if len(f:=line.split())>=4 and f[-2] in ('T','t')};assert funcs<=allowed,funcs-allowed
 assert 'gfc_' not in nm
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis)
 assert not has_fp(ins(dis)) and not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi|blr)\b',ins(dis),re.M)
 raw=elf.read_bytes();address=int(next(line.split()[0] for line in nm.splitlines() if line.endswith(' gcr_a53_layout')),16)
 layout=struct.unpack('<19I',allocated(raw,address,76));assert layout==(344,8,0,8,16,280,8,0,1,2,3,4,0,1,2,3,4,5,6),layout
 log=run(['qemu-aarch64','-cpu','cortex-a53',str(elf)],99 if mode=='negative' else 0);(out/(mode+'.log')).write_text(log)
 expected={'enabled':'GPR_A53_PASS7210\n','default':'GPR_DISABLED_PASS\n','zero':'GPR_DISABLED_PASS\n','constructor-off':'GPR_CONSTRUCTOR_OFF_PASS\n','consumer-off':'GPR_CONSUMER_OFF_PASS\n','negative':''}
 assert log==expected[mode],log
 runs.append({'mode':mode,'exit_code':99 if mode=='negative' else 0,'controls':7210 if mode=='enabled' else 0,'elf_sha256':hashlib.sha256(raw).hexdigest(),'layout':layout,'module_undefined':sorted(undefined)})
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
assert hashlib.sha256((src/'publication-vectors.h').read_bytes()).hexdigest()==binding['header_sha256']
report={'status':'A53_SERIALIZED_PUBLICATION_RAM_ABI_PASS','controls':7210,'runs':runs,'frames_bytes':frames,'commands':commands,'native_binding':binding,'hardware_access':False,'concurrency_proved':False,'production_hook_defined':False,'limits':['Linux-user QEMU serialized RAM only','Individual frames not production aggregate or exception nesting proof']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
