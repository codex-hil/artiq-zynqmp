#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Native C synthetic proposal oracle/preservation qualification, no MMIO."""
import ctypes as C,json,os,pathlib,subprocess
from gic_fault_admission_model import Binding,Event
from gic_saved_frame_model import Code,FrameBinding
from gic_frame_view_model import Banked,FrameReader
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
U=C.c_uint;Q=C.c_uint64;A32=C.c_uint8*32;A36=C.c_uint8*36
class B(C.Structure):
 _fields_=[('code_image',A32),('fault_image',A32),('text',A36)]+[(k,Q) for k in ('entry','load','recovery','end','request','fault_load','fault_recovery','address','esr','output','ram_begin','ram_end','caller','text_begin','text_end')]+[(k,U) for k in ('cpu','view','current_el','instruction')]
class E(C.Structure):
 _fields_=[('image',A32)]+[(k,Q) for k in ('request','pc','far','instruction','esr')]+[(k,U) for k in ('cpu','view','current_el','handler_el','kind','active','nested','recoverable')]
class K(C.Structure):
 _fields_=[('image_sha256',A32),('elr',Q),('spsr',Q)]+[(k,U) for k in ('cpu','view','handler_el','same_stack_claim','synthetic')]
class I(C.Structure):
 _fields_=[('binding',B),('event',E),('banked',K),('raw',C.c_uint8*208),('layout',A32),('raw_size',C.c_size_t),('layout_size',C.c_size_t),('saved_sp',Q),('banked_present',U)]
def run(cmd):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 assert cp.returncode==0,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
abi=json.loads(pathlib.Path('load-abi-fixture.json').read_text());audit=json.loads(pathlib.Path('vector-frame-fixture.json').read_text());syms={k:int(v,16) for k,v in abi['linked_symbols'].items()}
x=I();b=x.binding;e=x.event;k=x.banked
for target in (b.code_image,b.fault_image,e.image,k.image_sha256):target[:]=bytes.fromhex(abi['elf_sha256'])
b.text[:]=bytes.fromhex(abi['text_hex']);b.entry=syms['gfl_typer_probe'];b.load=b.fault_load=e.pc=k.elr=syms['gfl_load_pc'];b.recovery=b.fault_recovery=syms['gfl_recovery_pc'];b.end=syms['gfl_probe_end']
b.request=e.request=1;b.address=e.far=0xf9010004;b.esr=e.esr=0x96000010;b.instruction=e.instruction=0xb9400020
b.output=b.ram_begin=0x200000;b.ram_end=0x201000;b.caller=0x30004;b.text_begin=0x30000;b.text_end=0x31000
b.current_el=e.current_el=e.handler_el=k.handler_el=3;e.active=e.recoverable=k.same_stack_claim=k.synthetic=x.banked_present=1;k.spsr=0xa00003cd
x.raw_size=176;x.layout_size=32;x.saved_sp=0x3fff50;x.layout[:]=bytes.fromhex(audit['retained_elf_sha256'])
for register,offset in audit['slot_offsets_from_saved_sp'].items():
 reg=int(register[1:]);value=b.address if reg==1 else b.output if reg==2 else b.caller if reg==30 else 0x123456789abcdef^reg
 x.raw[offset:offset+8]=value.to_bytes(8,'little')
def view(v):return ('secure','nonsecure')[v] if v<2 else 'unknown'
def boolean(v):return bool(v) if v in (0,1) else v
def oracle(x):
 b=x.binding;e=x.event;k=x.banked
 code=Code(bytes(b.code_image).hex(),b.entry,b.load,b.recovery,b.end,bytes(b.text))
 fault=Binding(bytes(b.fault_image).hex(),b.request,b.cpu,view(b.view),b.current_el,b.fault_load,b.fault_recovery,b.instruction,b.address,b.esr)
 binding=FrameBinding(fault,code,b.output,b.ram_begin,b.ram_end,b.caller,b.text_begin,b.text_end)
 event=Event(bytes(e.image).hex(),e.request,e.cpu,view(e.view),e.current_el,e.handler_el,'synchronous' if e.kind==0 else 'unrelated',e.pc,e.far,e.instruction,e.esr,boolean(e.active),boolean(e.nested),boolean(e.recoverable))
 banked=Banked(bytes(k.image_sha256).hex(),k.cpu,view(k.view),k.handler_el,k.elr,k.spsr,boolean(k.same_stack_claim),'synthetic' if k.synthetic==1 else 'invalid') if x.banked_present==1 else None
 layout=bytes(x.layout).hex() if x.layout_size==32 else ''
 result=FrameReader(binding).propose(event,bytes(x.raw)[:x.raw_size],x.saved_sp,banked,layout)
 return (1,result.target) if result.classification=='MOCK_CONTINUATION_PROPOSAL' else (0,0)
base=bytes(x);expected=[];vectors=out/'vectors.bin'
with vectors.open('wb') as f:
 f.write(base);expected.append(oracle(x))
 for byte in range(len(base)):
  for bit in range(8):
   raw=bytearray(base);raw[byte]^=1<<bit;sample=I.from_buffer_copy(raw);f.write(raw);expected.append(oracle(sample))
assert expected[0][0]==1 and any(v[0]==0 for v in expected)
common=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror','-fno-builtin']
runs=[];runtime_helpers={}
for mode,defs in [('enabled',['-DGFP_ENABLE_RAM_ONLY=1','-DGFV_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGFP_ENABLE_RAM_ONLY=0','-DGFV_ENABLE_RAM_ONLY=0']),('no-decoder',['-DGFP_ENABLE_RAM_ONLY=1'])]:
 image=out/mode;run(common+['-fsanitize=address,undefined','-fno-omit-frame-pointer',*defs,'gic_frame_proposal_ram.c','gic_frame_view_ram.c','test_gic_frame_proposal_ram.c','-o',str(image)])
 layout=tuple(map(int,run([str(image)]).split()));wanted=(C.sizeof(I),C.sizeof(B),C.sizeof(E),C.sizeof(K),I.raw.offset,I.layout.offset,I.raw_size.offset,I.saved_sp.offset,I.banked_present.offset)
 assert layout==wanted,(layout,wanted)
 log=run([str(image),str(vectors)]);(out/(mode+'.log')).write_text(log)
 actual=[tuple(map(int,line.split())) for line in log.splitlines()]
 assert actual==(expected if mode=='enabled' else [(0,0)]*len(expected)),mode
 obj=out/(mode+'.o');run(common+defs+['-c','gic_frame_proposal_ram.c','-o',str(obj)])
 nm=run(['nm','-S',str(obj)]);(out/(mode+'.nm')).write_text(nm)
 undefined=run(['nm','-u',str(obj)]).split();names=sorted(undefined[i+1] for i in range(0,len(undefined),2));assert names==(['__stack_chk_fail','gfv_decode'] if mode in ('enabled','no-decoder') else []),undefined
 dis=run(['objdump','-dr',str(obj)]);(out/(mode+'.dis')).write_text(dis)
 if mode in ('enabled','no-decoder'):assert '__stack_chk_fail' in dis and '%fs:0x28' in dis
 runtime_helpers[mode]=names
 assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
 run(['objcopy','-O','binary','--only-section=.text',str(obj),str(out/(mode+'.text'))])
 runs.append({'mode':mode,'vectors':len(expected),'matches':sum(v[0] for v in actual)})
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
report={'status':'NATIVE_RAM_PROPOSAL_ORACLE_PASS','vectors':len(expected),'oracle_proposals':sum(v[0] for v in expected),'oracle_delegations':sum(not v[0] for v in expected),'input_layout':wanted,'runs':runs,'native_runtime_helpers':runtime_helpers,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'recovery_performed':False,'handler_installed':False,'limits':['Native synthetic RAM packet only, not a handler or captured exception frame','Preflight buffer-contract failures leave state/result unchanged; valid calls consume once','All logical decisions compared against Python model across every input packet bit','No A53 proposal-layer ABI/time/atomicity or platform recovery qualification']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','vectors','oracle_proposals','oracle_delegations','input_layout','runs')},indent=2))
