#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""A53 Linux-user synthetic RAM decode/ABI qualification; no MMIO/handler."""
import hashlib,json,os,pathlib,re,struct,subprocess
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
fixture=json.loads((src/'vector-frame-fixture.json').read_text())
(out/'frame_fixture.h').write_text('#if defined(GFV_ENABLE_RAM_ONLY) && GFV_ENABLE_RAM_ONLY\nstatic const unsigned char fixture_hash[32]={'+','.join(str(x) for x in bytes.fromhex(fixture['retained_elf_sha256']))+'};\nstatic const int fixture_offsets[31]={'+','.join(str(fixture['slot_offsets_from_saved_sp'].get('x'+str(i),-1)) for i in range(31))+'};\n#endif\n')
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
def run(cmd,expected=0):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==expected,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage','-I'+str(src),'-I'+str(out)]
allowed={'gfv_decode','gfv_slot_for_register','extent','overlaps','little_word','rejected','main','call6','gfv_a53_check','memset','memcpy','memcmp','mmap','mprotect','munmap','malloc','free','sysconf','puts','gfv_a53_pass','gfv_a53_entry'}
def has_fp_operand(instructions):
 for line in instructions.splitlines():
  fields=line.split('//',1)[0].strip().split(None,1)
  if len(fields)!=2:continue
  mnemonic,operands=fields
  if mnemonic in ('b','bl') or mnemonic.startswith('b.'):continue
  if mnemonic in ('cbz','cbnz','tbz','tbnz','adr','adrp'):operands=operands.split(',')[0]
  operands=re.sub(r'\b[0-9a-f]+\s+<[^>]+>','',operands)
  if re.search(r'\b[qdsv][0-9]+\b',operands):return True
 return False
# Branch/address labels are not register operands; real FP/SIMD remains rejected.
for ins in ('b d0 <gfv_decode+0xd0>','b.eq d0 <label>','cbz x0, d0 <label>','tbz x0, #1, d0 <label>','adrp x1, d0 <label>','mov x0, x1 // d0'):
 assert not has_fp_operand(ins),ins
for ins in ('fmov d0, x0','ldr q0, [x1]','str s1, [x2]','mov v0.16b, v1.16b'):
 assert has_fp_operand(ins),ins
frames={};runs=[];layouts={}
for mode,defs in [('enabled',['-DGFV_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGFV_ENABLE_RAM_ONLY=0']),('negative',['-DGFV_ENABLE_RAM_ONLY=1','-DGFV_FORCE_FAILURE'])]:
 objects=[];frame={}
 for unit in ('gic_frame_view_ram','test_gic_frame_view_ram','gic_frame_view_a53_support'):
  obj=out/(mode+'-'+unit+'.o');run([str(prefix)+'-gcc',*common,'-DGFV_TEST_A53',*defs,'-c',str(src/(unit+'.c')),'-o',str(obj)]);objects.append(str(obj))
  for line in (out/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
 frames[mode]=frame
 own=lambda name:max(v for k,v in frame.items() if k==name or k.startswith(name+'.'))
 assert own('gfv_decode')<=256 and own('gfv_slot_for_register')<=64
 nm=run([str(prefix)+'-nm','-S',objects[0]]);(out/(mode+'-module.nm')).write_text(nm)
 assert not run([str(prefix)+'-nm','-u',objects[0]]).strip()
 assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
 module_dis=run([str(prefix)+'-objdump','-d',objects[0]]);(out/(mode+'-module.dis')).write_text(module_dis)
 module_ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',module_dis,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|blr)\b',module_ins,re.M)
 assert not has_fp_operand(module_ins)
 run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',objects[0],str(out/(mode+'.text'))])
 elf=out/(mode+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 symbols=run([str(prefix)+'-nm','-S',str(elf)]);(out/(mode+'.nm')).write_text(symbols)
 functions={f[-1].split('.')[0] for line in symbols.splitlines() if len(f:=line.split())>=4 and f[-2] in ('t','T')}
 assert functions<=allowed|{'_start'},functions-allowed
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis)
 ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins,re.M)
 assert not has_fp_operand(ins)
 address=int(next(line.split()[0] for line in symbols.splitlines() if line.endswith(' gfv_a53_layout')),16)
 raw=elf.read_bytes();shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)];row=next(r for r in rows if r[1]!=8 and r[2]&2 and r[3]<=address and address+48<=r[3]+r[5])
 layout=struct.unpack_from('<12I',raw,row[4]+address-row[3]);assert layout==(232,8,72,8,176,184,192,200,208,212,216,224),layout;layouts[mode]=layout
 digest=hashlib.sha256(raw).hexdigest()
 log=run(['qemu-aarch64','-cpu','cortex-a53',str(elf)],99 if mode=='negative' else 0);(out/(mode+'.log')).write_text(log)
 if mode=='negative':assert 'PASS' not in log
 else:assert log==('GFV_A53_PASS2278\n' if mode=='enabled' else 'PASS disabled no access\n'),log
 assert hashlib.sha256(elf.read_bytes()).hexdigest()==digest
 runs.append({'mode':mode,'exit_code':99 if mode=='negative' else 0,'elf_sha256':digest})
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
report={'status':'A53_RAM_FRAME_DECODER_ABI_PASS','enabled_controls':2278,'runs':runs,'frames_bytes':frames,'layouts':layouts,'disabled_zero_text_identical':True,'module_has_no_bss_or_undefined_symbols':True,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'handler_installed':False,'limits':['A53 Linux-user RAM only, Linux syscall support is test-only','No real frame/banked capture, exception return, MMIO or service coexistence','Static own frames recorded including compiler parts, no production aggregate/time claim']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','enabled_controls','frames_bytes','layouts')},indent=2))
