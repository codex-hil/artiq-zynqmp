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
# Generate a private Linux-user support copy, preserving qualified syscall helpers.
text=(src/'gic_capture_record_a53_support.c').read_text().replace('#include "gic_capture_record_ram.h"','#include "gic_record_diagnostic_ram.h"')
start=text.index('const uint32_t gcr_a53_layout[]=');end=text.index('\nstatic long call6',start)
text=text[:start]+"const uint32_t gcr_a53_layout[]={sizeof(struct grd_view),_Alignof(struct grd_view),offsetof(struct grd_view,slots),offsetof(struct grd_view,unverified_context),offsetof(struct grd_view,saved_sp),offsetof(struct grd_view,interrupted_sp),offsetof(struct grd_view,saved_sp_known),offsetof(struct grd_view,interrupted_sp_known),offsetof(struct grd_view,banked_known),offsetof(struct grd_view,hardware_admitted),offsetof(struct grd_view,runtime_admitted),offsetof(struct grd_view,physical_complete),offsetof(struct grd_view,recovery_performed),offsetof(struct grd_view,handler_installed)};"+text[end:]
text=text.replace('assert(cases==2527);puts("GCR_A53_PASS2527");','assert(cases==GRD_EXPECTED);puts("GRD_A53_PASS");')
(out/'diagnostic-support.c').write_text(text)
frames={};runs=[]
allowed={'grd_decode','extent','gcr_build','overlap','reject','rejected','main','call6','gcr_a53_check','memset','memcpy','memcmp','mmap','mprotect','munmap','malloc','free','sysconf','puts','gcr_a53_pass','gcr_a53_entry','_start'}
for suite,expected in [('ram',3595),('edges',648)]:
 for mode,defs in [('enabled',['-DGRD_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGRD_ENABLE_RAM_ONLY=0']),('negative',['-DGRD_ENABLE_RAM_ONLY=1','-DGRD_TEST_FORCE_FAILURE=1'])]:
  key=suite+'-'+mode;objects=[];frames[key]={}
  for unit,path in [('diagnostic',src/'gic_record_diagnostic_ram.c'),('record',src/'gic_capture_record_ram.c'),('test',src/('test_gic_record_diagnostic_'+suite+'.c')),('support',out/'diagnostic-support.c')]:
   obj=out/(key+'-'+unit+'.o')
   run([str(prefix)+'-gcc',*common,'-Wno-unused-function','-Wno-unused-variable','-DGCR_ENABLE_RAM_ONLY=1','-DGRD_TEST_A53','-DGRD_EXPECTED='+str(expected),*defs,'-c',str(path),'-o',str(obj)])
   objects.append(str(obj));frame={}
   for line in obj.with_suffix('.su').read_text().splitlines():
    name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
   frames[key][unit]=frame
  nm=run([str(prefix)+'-nm','-S',objects[0]]);assert not run([str(prefix)+'-nm','-u',objects[0]]).strip()
  assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
  dis=run([str(prefix)+'-objdump','-d',objects[0]]);(out/(key+'-module.dis')).write_text(dis)
  assert not has_fp(ins(dis)) and not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|blr)\b',ins(dis),re.M)
  run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',objects[0],str(out/(key+'.text'))])
  elf=out/(key+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
  assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
  nm=run([str(prefix)+'-nm','-S',str(elf)]);(out/(key+'.nm')).write_text(nm)
  funcs={f[-1].split('.')[0] for line in nm.splitlines() if len(f:=line.split())>=4 and f[-2] in ('T','t')};assert funcs<=allowed,funcs-allowed
  assert 'gfc_' not in nm
  dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(key+'.dis')).write_text(dis)
  assert not has_fp(ins(dis)) and not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins(dis),re.M)
  raw=elf.read_bytes();address=int(next(line.split()[0] for line in nm.splitlines() if line.endswith(' gcr_a53_layout')),16)
  layout=struct.unpack('<14I',allocated(raw,address,56));assert layout==(280,8,0,176,232,240,248,252,256,260,264,268,272,276),layout
  log=run(['qemu-aarch64','-cpu','cortex-a53',str(elf)],99 if mode=='negative' else 0);(out/(key+'.log')).write_text(log)
  assert log==('' if mode=='negative' else 'GRD_A53_PASS\n' if mode=='enabled' else 'GRD_DISABLED_PASS\n' if suite=='ram' else 'GRD_EDGE_DISABLED_PASS\n'),log
  runs.append({'suite':suite,'mode':mode,'exit_code':99 if mode=='negative' else 0,'controls':expected if mode=='enabled' else 0,'elf_sha256':hashlib.sha256(raw).hexdigest(),'layout':layout})
 for mode in ['default','zero']:assert (out/(suite+'-default.text')).read_bytes()==(out/(suite+'-'+mode+'.text')).read_bytes()
report={'status':'A53_DIAGNOSTIC_CONSUMER_RAM_ABI_PASS','controls':4243,'runs':runs,'frames_bytes':frames,'commands':commands,'hardware_access':False,'recovery_admitted':False,'production_hook_defined':False,'limits':['Linux-user QEMU RAM tests; no EL3 or firmware deployment','Individual frames only, no production aggregate or time bound']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
