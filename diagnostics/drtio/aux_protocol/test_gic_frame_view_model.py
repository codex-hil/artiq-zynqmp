#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Actual slot-map fixtures, immutable buffers and refusal controls only."""
import json,pathlib,struct
from dataclasses import replace
from gic_fault_admission_model import Binding,Event,FIXTURE_ESR,FIXTURE_LDR_W0_X1
from gic_saved_frame_model import Code,FrameBinding
from gic_frame_view_model import Banked,decode,FrameReader,LAYOUT_ELF_SHA256
abi=json.loads(pathlib.Path('load-abi-fixture.json').read_text());audit=json.loads(pathlib.Path('vector-frame-fixture.json').read_text())
syms={k:int(v,16) for k,v in abi['linked_symbols'].items()};c=Code(abi['elf_sha256'],syms['gfl_typer_probe'],syms['gfl_load_pc'],syms['gfl_recovery_pc'],syms['gfl_probe_end'],bytes.fromhex(abi['text_hex']))
b=Binding(c.image_sha256,1,0,'secure',3,c.load,c.recovery,FIXTURE_LDR_W0_X1,0xf9010004,FIXTURE_ESR)
fb=FrameBinding(b,c,0x200000,0x200000,0x201000,0x30004,0x30000,0x31000)
e=Event(c.image_sha256,1,0,'secure',3,3,'synchronous',c.load,b.address,b.load_instruction,b.expected_esr,True,False,True)
banked=Banked(c.image_sha256,0,'secure',3,c.load,0xa00003cd,True);saved_sp=0x400000-176
assert audit['retained_elf_sha256']==LAYOUT_ELF_SHA256 and audit['integer_save_bytes']==176
assert audit['sync_elr_stack_slot'] is None and audit['sync_spsr_stack_slot'] is None
slots={int(name[1:]):offset for name,offset in audit['slot_offsets_from_saved_sp'].items()}
assert len(slots)==22
values={i:0x1020304050607080^i for i in slots};values.update({1:b.address,2:fb.private_output,30:fb.caller_return})
raw=bytearray(176)
for i,offset in slots.items():struct.pack_into('<Q',raw,offset,values[i])
raw=bytes(raw)
v=decode(raw,saved_sp,banked);assert v is not None and v.raw is raw and v.interrupted_sp==0x400000
for i in range(31):assert v.x[i]==values.get(i)
assert v.missing_registers==tuple(audit['registers_not_spilled'])
partial=decode(raw,saved_sp);assert partial.elr is None and partial.spsr is None and partial.interrupted_sp is None
cases=0;proposals=0;delegated=0
def check(buffer=raw,sp=saved_sp,context=banked,event=e,binding=fb,layout=LAYOUT_ELF_SHA256,match=True):
 global cases,proposals,delegated
 before=bytes(buffer) if type(buffer) in (bytes,bytearray,memoryview) else buffer
 reader=FrameReader(binding);out=reader.propose(event,buffer,sp,context,layout)
 assert not any((out.hardware_admitted,out.runtime_admitted,out.physical_complete,out.recovery_performed,out.handler_installed))
 assert (bytes(buffer) if type(buffer) in (bytes,bytearray,memoryview) else buffer)==before
 if match:
  assert out.classification=='MOCK_CONTINUATION_PROPOSAL' and out.target==c.recovery
  assert out.view.raw is buffer and out.view.elr==c.load and out.view.spsr==context.spsr
  for i in range(20,29):assert out.view.x[i] is None
  proposals+=1
 else:
  assert out.classification=='DELEGATE_PREVIOUS' and out.target is None
  delegated+=1
 repeated=reader.propose(e,raw,saved_sp,banked);assert repeated.classification=='DELEGATE_PREVIOUS' and repeated.reasons==('CONSUMED',)
 cases+=1
check()
# Every individual bit in each real slot: guard changes refuse; others preserved.
for register,offset in slots.items():
 for bit in range(64):
  changed=bytearray(raw);changed[offset+bit//8]^=1<<(bit%8);changed=bytes(changed)
  check(buffer=changed,match=register not in (1,2,30))
  decoded=decode(changed,saved_sp,banked)
  assert decoded.x[register]==values[register]^(1<<bit)
  for other in slots:
   if other!=register:assert decoded.x[other]==values[other]
for bit in range(64):
 check(context=replace(banked,elr=banked.elr^(1<<bit)),match=False)
 check(context=replace(banked,spsr=banked.spsr^(1<<bit)),match=bit>=5)
 check(event=replace(e,esr=e.esr^(1<<bit)),match=False)
for key,value in [('image_sha256','b'*64),('cpu',True),('cpu',1),('view','nonsecure'),('handler_el',1),('handler_el',True),('elr',True),('spsr',True),('kind','live'),('kind','unknown'),('same_stack_claim',False),('same_stack_claim',1)]:check(context=replace(banked,**{key:value}),match=False)
for value in [None,{},True]:check(context=value,match=False);check(binding=value,match=False);check(event=value,match=False)
for value in [b'',raw[:-1],raw+b'\0',bytes(208),bytearray(raw),memoryview(raw),None,{},True]:check(buffer=value,match=False)
for value in [0,-1,True,saved_sp+1,(1<<64)-176,(1<<64)-16,1<<64]:check(sp=value,match=False)
for value in ['',None,'b'*64,True]:check(layout=value,match=False)
for kind in ['irq','fiq','fpu','serror']:
 for nested in [True,False]:check(event=replace(e,kind=kind,nested_handler=nested),match=False)
for key,value in [('pc',c.load+4),('far',b.address+4),('image_sha256','b'*64),('request_id',2),('view','nonsecure'),('active_load',False),('nested_handler',True),('platform_recoverable_claim',False)]:check(event=replace(e,**{key:value}),match=False)
print(json.dumps({'status':'PASS','cases':cases,'proposals':proposals,'delegated':delegated,'physical_complete':False,'recovery_performed':False}))
