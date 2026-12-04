#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Compile-only copy/vector equivalence and unbound capture ABI, no execution."""
import hashlib,json,os,pathlib,re,struct,subprocess,tarfile
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);work=out/'work';work.mkdir();manifest=json.loads((src/'bundle-manifest.json').read_text());commands=[]
with tarfile.open(src/'inputs.tar.gz') as archive:
 members=archive.getmembers();assert {m.name for m in members}==set(manifest)
 for member in members:
  assert member.isfile() and not pathlib.PurePosixPath(member.name).is_absolute() and '..' not in pathlib.PurePosixPath(member.name).parts
  raw=archive.extractfile(member).read();assert hashlib.sha256(raw).hexdigest()==manifest[member.name]
  p=work/member.name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
def run(cmd,success=True):
 commands.append(cmd);cp=subprocess.run(cmd,cwd=work,capture_output=True,text=True,timeout=60)
 assert (cp.returncode==0)==success,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
# ELF object parser retains raw relocation and target identity, not text normalization.
def parse(path):
 raw=path.read_bytes();assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
 shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)];strings=raw[rows[names][4]:rows[names][4]+rows[names][5]]
 names=[strings[r[0]:].split(b'\0',1)[0].decode() for r in rows];sections={n:raw[r[4]:r[4]+r[5]] for n,r in zip(names,rows) if r[1]!=8};symrow=rows[names.index('.symtab')];st=rows[symrow[6]];strings=raw[st[4]:st[4]+st[5]];symbols=[]
 for off in range(symrow[4],symrow[4]+symrow[5],24):
  name,info,other,index,value,n=struct.unpack_from('<IBBHQQ',raw,off);label=strings[name:].split(b'\0',1)[0].decode()
  if info&15==3:label=names[index]
  symbols.append((label,index,value,n))
 relocs={}
 for name,row in zip(names,rows):
  if row[1]==4:
   entries=[]
   for off in range(row[4],row[4]+row[5],24):
    addr,info,addend=struct.unpack_from('<QQq',raw,off);entries.append((addr,info&0xffffffff,symbols[info>>32][0],addend))
   relocs[name]=entries
 return raw,sections,symbols,relocs
common=['-DSDT','-MMD','-MP','-I'+str(work/'gen-include'),'-isystem',str(work/'bsp-include'),'-specs='+str(work/'Xilinx.spec'),'-I'+str(work/'bsp-include')]
for mode,path,defs in [('original','original/asm_vectors.S',[]),('default','copy/asm_vectors.S',[]),('zero','copy/asm_vectors.S',['-DGFC_ENABLE_COPY_ONLY_CAPTURE=0']),('enabled','copy/asm_vectors.S',['-DGFC_ENABLE_COPY_ONLY_CAPTURE=1'])]:
 run([str(prefix)+'-gcc',*common,*defs,'-c',path,'-o',mode+'.o'])
 (out/(mode+'.dis')).write_text(run([str(prefix)+'-objdump','-D','-r','--section=.vectors',mode+'.o']))
ref=parse(work/'retained-vectors.o');original=parse(work/'original.o');default=parse(work/'default.o');zero=parse(work/'zero.o');enabled=parse(work/'enabled.o')
assert original[0]==ref[0] and default[0]==ref[0] and zero[0]==ref[0],'default-off object identity failed'
assert enabled[1]['.vectors']==ref[1]['.vectors'],'original vector bytes changed'
expected=[(addr,kind,'gfc_copy_capture_wrapper' if symbol=='SynchronousInterrupt' else symbol,addend) for addr,kind,symbol,addend in ref[3]['.rela.vectors']]
assert sum(symbol=='SynchronousInterrupt' for _,_,symbol,_ in ref[3]['.rela.vectors'])==1
assert enabled[3]['.rela.vectors']==expected
words=(0xa9bf7bfd,0x910043e0,0xd53e4021,0xd53e4002,0xd53e5203,0xd53e6004,0xd53800a5,0xd5384246,0xd53b4227,0x94000000,0xa8c17bfd,0x14000000)
assert enabled[1]['.text.gfc_capture_wrapper']==struct.pack('<12I',*words)
assert enabled[3]['.rela.text.gfc_capture_wrapper']==[(36,283,'gfc_copy_capture_unbound',0),(44,282,'SynchronousInterrupt',0)]
assert not any('gfc_' in symbol for symbol,_,_,_ in default[2])
for name,index,value,n in ref[2]:
 if name in ('FPUContext','FPUContextBase','FPUStatus','SynchronousInterruptHandler','restorecontext','IRQInterruptHandler','FIQInterruptHandler','SErrorInterruptHandler'):
  assert [(v,s) for label,_,v,s in enabled[2] if label==name]==[(value,n)]
wrapper_dis=run([str(prefix)+'-objdump','-dr','--section=.text.gfc_capture_wrapper','enabled.o']);(out/'wrapper.dis').write_text(wrapper_dis)
assert not re.search(r'\b(?:msr|eret|hvc|smc|svc)\b',wrapper_dis)
# Link sentinels define ONLY historical externals; capture must remain unresolved.
(work/'sentinels.S').write_text('.text\n'+''.join('.global '+n+'\n'+n+':\n ret\n' for n in ('_boot','IRQInterrupt','FIQInterrupt','SErrorInterrupt','SynchronousInterrupt')))
run([str(prefix)+'-gcc','-c','sentinels.S','-o','sentinels.o']);run([str(prefix)+'-ld','-Ttext=0x10000','-e','_boot','default.o','sentinels.o','-o','default-inspection.elf'])
assert not run([str(prefix)+'-nm','-u','default-inspection.elf']).strip()
log=run([str(prefix)+'-ld','-Ttext=0x10000','-e','_boot','enabled.o','sentinels.o','-o','must-not-link.elf'],False);assert 'undefined reference' in log and 'gfc_copy_capture_unbound' in log;(out/'missing-hook-link-refused.log').write_text(log)
(work/'override').mkdir();(work/'override/bspconfig.h').write_text('#define EL3 0\n')
log=run([str(prefix)+'-gcc','-I'+str(work/'override'),*common,'-DGFC_ENABLE_COPY_ONLY_CAPTURE=1','-c','copy/asm_vectors.S','-o','wrong-el.o'],False);assert 'copy-only capture requires EL3' in log;(out/'wrong-el-refused.log').write_text(log)
(work/'prototype.c').write_text('#include "gic_vector_capture_copy.h"\nvoid (*capture)(const void*,uint64_t,uint64_t,uint64_t,uint64_t,uint64_t,uint64_t,uint64_t)=gfc_copy_capture_unbound;\n')
run([str(prefix)+'-gcc','-std=c11','-Wall','-Wextra','-Werror','-I'+str(src),'-DGFC_ENABLE_COPY_ONLY_CAPTURE=1','-fsyntax-only','prototype.c'])
log=run([str(prefix)+'-gcc','-std=c11','-I'+str(src),'-fsyntax-only','prototype.c'],False);assert 'gfc_copy_capture_unbound' in log;(out/'disabled-header-refused.log').write_text(log)
report={'status':'COPY_ONLY_DEFAULT_OFF_VECTOR_IDENTITY_UNBOUND_CAPTURE_ABI_PASS','default_zero_original_full_object_identical':True,'enabled_original_vector_bytes_identical':True,'enabled_only_vector_relocation_change':'SynchronousInterrupt CALL26 -> gfc_copy_capture_wrapper','prior_fpu_irq_fiq_serror_symbols_and_relocations_preserved':True,'wrapper_bytes':48,'wrapper_own_stack_bytes':16,'wrapper_instruction_words':[hex(w) for w in words],'missing_hook_link_refused':True,'wrong_el_refused':True,'header_default_hidden':True,'retained_object_sha256':hashlib.sha256(ref[0]).hexdigest(),'bundle_inputs':manifest,'commands':commands,'executed_generated_code':False,'hardware_accessed':False,'runtime_admitted':False,'handler_installed':False,'physical_complete':False,'limits':['Compile-only copied vector/wrapper; no hook definition or linked enabled runtime','Eight raw integer arguments do not authenticate live image/security/request/ownership','No ELR/SPSR/DAIF/SCR/MMU/GIC write or recovery action; prior default handler still nonreturns','Wrapper16B excludes capture callee/vector/IRQ/FPU nesting; no production budget/time bound']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(report['status'])
