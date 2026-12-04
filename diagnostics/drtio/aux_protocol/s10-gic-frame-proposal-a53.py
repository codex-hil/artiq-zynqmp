#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""A53 Linux-user proposal oracle tests only; no MMIO or exception execution."""
import ctypes as C,hashlib,json,os,pathlib,re,struct,subprocess
from gic_frame_proposal_vectors import vectors,I,B,E,K
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);blob,expected=vectors();(out/'vectors.bin').write_bytes(blob)
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf';commands=[]
def run(cmd):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==0,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
def has_fp(instructions):
 for line in instructions.splitlines():
  fields=line.split('//',1)[0].strip().split(None,1)
  if len(fields)!=2:continue
  mnemonic,operands=fields
  if mnemonic in ('b','bl') or mnemonic.startswith('b.'):continue
  if mnemonic in ('cbz','cbnz','tbz','tbnz','adr','adrp'):operands=operands.split(',')[0]
  operands=re.sub(r'\b[0-9a-f]+\s+<[^>]+>','',operands)
  if re.search(r'\b[qdsv][0-9]+\b',operands):return True
 return False
assert not has_fp('b d0 <label>') and not has_fp('cbz x0, d0 <label>') and has_fp('fmov d0, x0') and has_fp('ldr q0, [x1]')
def instructions(dis):return '\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
def allocated(raw,address,n):
 assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
 shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)];row=next(r for r in rows if r[1]!=8 and r[2]&2 and r[3]<=address and address+n<=r[3]+r[5])
 return raw[row[4]+address-row[3]:row[4]+address-row[3]+n]
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage','-I'+str(src)]
units=('gic_frame_proposal_ram','gic_frame_view_ram','test_gic_frame_proposal_a53','gic_frame_proposal_a53_support')
allowed={'gfp_evaluate','binding_ok','extent','overlap','same','word','gfv_decode','gfv_slot_for_register','little_word','overlaps','main','call3','gfp_test_check','memset','memcpy','memcmp','gfp_test_read','gfp_test_emit','gfp_test_done','_start'}
frames={};runs=[];layouts={}
for mode,defs in [('enabled',['-DGFP_ENABLE_RAM_ONLY=1','-DGFV_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGFP_ENABLE_RAM_ONLY=0','-DGFV_ENABLE_RAM_ONLY=0']),('no-decoder',['-DGFP_ENABLE_RAM_ONLY=1']),('negative',['-DGFP_ENABLE_RAM_ONLY=1','-DGFV_ENABLE_RAM_ONLY=1','-DGFP_FORCE_FAILURE'])]:
 objects=[];frames[mode]={}
 for unit in units:
  obj=out/(mode+'-'+unit+'.o');run([str(prefix)+'-gcc',*common,*defs,'-c',str(src/(unit+'.c')),'-o',str(obj)]);objects.append(str(obj));frame={}
  for line in (out/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
  frames[mode][unit]=frame
  if unit in units[:2]:
   nm=run([str(prefix)+'-nm','-S',str(obj)]);(out/(mode+'-'+unit+'.nm')).write_text(nm)
   names=run([str(prefix)+'-nm','-u',str(obj)]).split();assert names==(['U','gfv_decode'] if unit==units[0] and mode in ('enabled','no-decoder','negative') else []),names
   assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
   dis=run([str(prefix)+'-objdump','-d',str(obj)]);(out/(mode+'-'+unit+'.dis')).write_text(dis);ins=instructions(dis)
   assert not has_fp(ins) and not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi|blr)\b',ins,re.M)
   run([str(prefix)+'-objcopy','-O','binary','--only-section=.text',str(obj),str(out/(mode+'-'+unit+'.text'))])
 elf=out/(mode+'.elf');run([str(prefix)+'-gcc','-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',*objects,'-o',str(elf)])
 assert not run([str(prefix)+'-nm','-u',str(elf)]).strip()
 nm=run([str(prefix)+'-nm','-S',str(elf)]);(out/(mode+'.nm')).write_text(nm)
 funcs={f[-1].split('.')[0] for line in nm.splitlines() if len(f:=line.split())>=4 and f[-2] in ('t','T')};assert funcs<=allowed,funcs-allowed
 dis=run([str(prefix)+'-objdump','-d',str(elf)]);(out/(mode+'.dis')).write_text(dis);ins=instructions(dis)
 assert not has_fp(ins) and not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins,re.M)
 raw=elf.read_bytes();address=int(next(line.split()[0] for line in nm.splitlines() if line.endswith(' gfp_test_layout')),16)
 layout=struct.unpack('<11I',allocated(raw,address,44));wanted=(C.sizeof(I),C.sizeof(B),C.sizeof(E),C.sizeof(K),I.raw.offset,I.layout.offset,I.raw_size.offset,I.saved_sp.offset,I.banked_present.offset,32,4);assert layout==wanted,(layout,wanted);layouts[mode]=layout
 digest=hashlib.sha256(raw).hexdigest();cmd=['qemu-aarch64','-cpu','cortex-a53',str(elf)];commands.append(cmd)
 cp=subprocess.run(cmd,input=blob,capture_output=True,timeout=60);(out/(mode+'.bin')).write_bytes(cp.stdout);(out/(mode+'.stderr')).write_bytes(cp.stderr)
 assert not cp.stderr,(mode,cp.stderr)
 if mode=='negative':assert cp.returncode==99 and not cp.stdout
 else:
  desired=expected if mode=='enabled' else [(0,0)]*len(expected)
  wanted_raw=b''.join(struct.pack('<QQ',*v) for v in desired)+struct.pack('<QQ',(1<<64)-1,len(expected))
  assert cp.returncode==0 and cp.stdout==wanted_raw,(mode,cp.returncode,len(cp.stdout),len(wanted_raw))
 assert hashlib.sha256(elf.read_bytes()).hexdigest()==digest
 runs.append({'mode':mode,'exit_code':cp.returncode,'vectors':len(expected) if mode!='negative' else 0,'proposals':sum(v[0] for v in expected) if mode=='enabled' else 0,'elf_sha256':digest,'output_sha256':hashlib.sha256(cp.stdout).hexdigest()})
for unit in units[:2]:assert (out/('default-'+unit+'.text')).read_bytes()==(out/('zero-'+unit+'.text')).read_bytes()
report={'status':'A53_RAM_PROPOSAL_ORACLE_ABI_PASS','vectors':len(expected),'oracle_proposals':sum(v[0] for v in expected),'oracle_delegations':sum(not v[0] for v in expected),'both_view_positive_seeds':True,'runs':runs,'frames_bytes':frames,'layouts':layouts,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'recovery_performed':False,'handler_installed':False,'limits':['A53 Linux-user synthetic RAM packets only, test support syscalls not firmware','Static frames reported per unit including parts; no production aggregate/bus-time bound','No actual stack/banked capture, exception return, load or MMIO execution']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','vectors','oracle_proposals','oracle_delegations','frames_bytes')},indent=2))
