#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Compile/disassemble only; NEVER invokes generated A53 code or QEMU."""
import hashlib,json,os,pathlib,re,struct,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
def run(cmd,success=True):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert (cp.returncode==0)==success,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
expected=(0xaa0003e2,0xd2800081,0xf2bf2021,0xb9400020,0xb9000040,0x52800000,0xd65f03c0,0x52800040,0xd65f03c0)
offsets={'gfl_typer_probe':0,'gfl_load_pc':12,'gfl_recovery_pc':28,'gfl_probe_end':36}
def verify(raw,symbols,base):
 assert len(raw)==36 and struct.unpack('<9I',raw)==expected
 assert symbols=={name:base+offset for name,offset in offsets.items()}
def symbols(path):
 text=run([str(prefix)+'-nm','-n',str(path)])
 return {f[2]:int(f[0],16) for line in text.splitlines() if len(f:=line.split())==3 and f[2] in offsets}
common=['-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding']
for mode,defs in [('default',[]),('zero',['-DGFL_ENABLE_COMPILE_ONLY=0']),('enabled',['-DGFL_ENABLE_COMPILE_ONLY=1'])]:
 obj=out/(mode+'.o');run([str(prefix)+'-gcc',*common,*defs,'-c','gic_fault_load_a53.S','-o',str(obj)])
 assert not re.search(r'^\s+U\s',run([str(prefix)+'-nm','-u',str(obj)]),re.M)
 nm=run([str(prefix)+'-nm','-S',str(obj)]);(out/(mode+'.nm')).write_text(nm)
 assert not any(f[-2] in ('b','B','d','D','U') for line in nm.splitlines() if len(f:=line.split())>=3 and re.fullmatch('[0-9a-f]+',f[0]))
 rawfile=out/(mode+'.text');run([str(prefix)+'-objcopy','-O','binary','--only-section=.text.gfl_probe',str(obj),str(rawfile)])
 if mode!='enabled':assert not rawfile.read_bytes() and not symbols(obj)
 else:verify(rawfile.read_bytes(),symbols(obj),0)
# Header advertises nothing by default; this deliberate reference must fail.
smoke=out/'abi.c';smoke.write_text('#include "gic_fault_load_a53.h"\n_Static_assert(sizeof(uint32_t)==4,"word");\nunsigned (*const abi)(uint32_t*)=gfl_typer_probe;\n')
run([str(prefix)+'-gcc',*common,'-std=c11','-Wall','-Wextra','-Werror','-I.','-DGFL_ENABLE_COMPILE_ONLY=1','-fsyntax-only',str(smoke)])
negative=run([str(prefix)+'-gcc',*common,'-std=c11','-I.','-fsyntax-only',str(smoke)],False);assert 'gfl_typer_probe' in negative; (out/'disabled-reference-rejected.log').write_text(negative)
elf=out/'enabled.elf';run([str(prefix)+'-ld','-Ttext=0x10000','-e','gfl_typer_probe',str(out/'enabled.o'),'-o',str(elf)])
rawfile=out/'linked.text';run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',str(elf),str(rawfile)])
verify(rawfile.read_bytes(),symbols(elf),0x10000)
assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/'enabled.dis').write_text(dis)
ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
assert not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|bl|blr|b)\b',ins,re.M)
assert not re.search(r'\b(?:sp|[qdsv][0-9]+|x(?:19|2[0-9]))\b',ins)
assert len(re.findall(r'^ldr\b',ins,re.M))==1 and len(re.findall(r'^str\b',ins,re.M))==1
mutants=0
for index in range(9):
 mutant=bytearray(rawfile.read_bytes());mutant[index*4]^=1
 try:verify(mutant,symbols(elf),0x10000)
 except AssertionError:mutants+=1
 else:raise AssertionError('instruction corruption accepted')
for name in offsets:
 bad=symbols(elf);bad[name]+=4
 try:verify(rawfile.read_bytes(),bad,0x10000)
 except AssertionError:mutants+=1
 else:raise AssertionError('symbol corruption accepted')
report={'status':'COMPILE_ONLY_A53_LOAD_ABI_PASS','executed_generated_code':False,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'handler_installed':False,'words':[hex(w) for w in expected],'linked_symbols':{k:hex(v) for k,v in symbols(elf).items()},'object_offsets':offsets,'instruction_bytes':36,'mutants_rejected':mutants,'disabled_header_reference_rejected':True,'elf_sha256':hashlib.sha256(elf.read_bytes()).hexdigest(),'commands':commands,'limits':['Instruction layout only; no load/abort/recovery execution or time bound','Recovery PC is not connected to any exception frame or handler','Private output mapping and live CPU/image/security/IRQ/FPU/service recovery remain unqualified']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','linked_symbols','instruction_bytes','mutants_rejected')},indent=2))
