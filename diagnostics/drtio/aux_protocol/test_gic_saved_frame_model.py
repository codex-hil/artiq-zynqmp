#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Preservation/denial controls over virtual data, not CPU fault injection."""
import json,pathlib,struct
from dataclasses import replace,asdict
from gic_fault_admission_model import Binding,Event,FIXTURE_ESR,FIXTURE_LDR_W0_X1
from gic_saved_frame_model import Code,Snapshot,FrameBinding,FrameModel,WORDS
fixture=json.loads(pathlib.Path('load-abi-fixture.json').read_text());syms={k:int(v,16) for k,v in fixture['linked_symbols'].items()}
c=Code(fixture['elf_sha256'],syms['gfl_typer_probe'],syms['gfl_load_pc'],syms['gfl_recovery_pc'],syms['gfl_probe_end'],bytes.fromhex(fixture['text_hex']))
b=Binding(c.image_sha256,1,0,'secure',3,c.load,c.recovery,FIXTURE_LDR_W0_X1,0xf9010004,FIXTURE_ESR)
fb=FrameBinding(b,c,0x200000,0x200000,0x201000,0x30004,0x30000,0x31000)
e=Event(b.image_sha256,b.request_id,0,'secure',3,3,'synchronous',c.load,b.address,b.load_instruction,b.expected_esr,True,False,True)
x=tuple(0x0123456789abcdef^i for i in range(31));x=tuple(b.address if i==1 else fb.private_output if i==2 else fb.caller_return if i==30 else n for i,n in enumerate(x))
f=Snapshot(x,0x400000,c.load,0xa00003cd,tuple(((1<<127)|0x123456789abcdef)^i for i in range(32)),0x1000000,0x8000000,b'\xa5\x5a\x81\x18')
cases=0;edits=0;delegated=0
def check(binding,event,frame,match):
 global cases,edits,delegated
 original=asdict(frame) if type(frame) is Snapshot else frame
 model=FrameModel(binding);out=model.transform(event,frame)
 assert not any((out.hardware_admitted,out.runtime_admitted,out.physical_complete,out.recovery_performed))
 assert (asdict(frame) if type(frame) is Snapshot else frame)==original
 if match:
  assert out.classification=='MOCK_ELR_EDIT_ONLY' and out.modeled_elr_changed
  changed=[key for key in original if getattr(out.snapshot,key)!=getattr(frame,key)]
  assert changed==['elr'] and out.snapshot.elr==binding.code.recovery
  assert out.snapshot.x is frame.x and out.snapshot.q is frame.q and out.snapshot.output is frame.output
  edits+=1
 else:
  assert out.classification=='DELEGATE_PREVIOUS' and not out.modeled_elr_changed
  assert out.snapshot is frame
  delegated+=1
 repeated=model.transform(e,f);assert repeated.classification=='DELEGATE_PREVIOUS' and repeated.reasons==('CONSUMED',) and repeated.snapshot is f
 cases+=1
check(fb,e,f,True)
# Arbitrary unrelated register bits must be preserved, not compared to fixtures.
for index in range(31):
 for bit in range(64):
  values=list(f.x);values[index]^=1<<bit
  check(fb,e,replace(f,x=tuple(values)),index not in (1,2,30))
for index in range(32):
 for bit in range(128):
  values=list(f.q);values[index]^=1<<bit
  check(fb,e,replace(f,q=tuple(values)),True)
for name,width in [('sp',64),('spsr',64),('fpcr',32),('fpsr',32)]:
 for bit in range(width):check(fb,e,replace(f,**{name:getattr(f,name)^(1<<bit)}),not (name=='sp' and (bit<4 or (f.sp^(1<<bit))==0) or name=='spsr' and bit<5))
for bit in range(32):
 output=(int.from_bytes(f.output,'little')^(1<<bit)).to_bytes(4,'little');check(fb,e,replace(f,output=output),True)
for bit in range(64):
 check(fb,replace(e,esr=e.esr^(1<<bit)),f,False)
 check(fb,e,replace(f,elr=f.elr^(1<<bit)),False)
for kind in ['irq','fiq','fpu','serror','unknown']:
 for nested in [False,True]:check(fb,replace(e,kind=kind,nested_handler=nested),f,False)
for key,value in [('pc',c.load+4),('far',b.address+4),('image_sha256','b'*64),('request_id',2),('cpu',1),('current_el',1),('handler_el',1),('view','nonsecure'),('instruction',0),('active_load',False),('nested_handler',True),('platform_recoverable_claim',False)]:check(fb,replace(e,**{key:value}),f,False)
for byte in range(36):
 for bit in range(8):
  text=bytearray(c.text);text[byte]^=1<<bit;check(replace(fb,code=replace(c,text=bytes(text))),e,f,False)
for key in ['entry','load','recovery','end']:
 for bit in range(64):check(replace(fb,code=replace(c,**{key:getattr(c,key)^(1<<bit)})),e,f,False)
for key,value in [('private_output',True),('private_output',0),('private_output',0x200001),('private_ram_end',0x200003),('private_ram_begin',0),('caller_return',c.recovery),('caller_return',0x30005),('caller_text_end',0x30004)]:check(replace(fb,**{key:value}),e,f,False)
for key,value in [('x',list(f.x)),('x',f.x[:-1]),('x',(False,)+f.x[1:]),('q',f.q[:-1]),('q',(1<<128,)+f.q[1:]),('fpcr',True),('fpsr',1<<32),('sp',True),('spsr',True),('output',bytearray(f.output)),('output',b'')]:check(fb,e,replace(f,**{key:value}),False)
for bad in [None,{},True]:check(bad,e,f,False);check(fb,bad,f,False);check(fb,e,bad,False)
print(json.dumps({'status':'PASS','cases':cases,'modeled_edits':edits,'delegated':delegated,'physical_complete':False,'recovery_performed':False}))
