#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Synthetic fault matching controls, no CPU exception injection."""
from dataclasses import replace,asdict
from gic_fault_admission_model import Binding,Event,Model,FIXTURE_ESR,FIXTURE_LDR_W0_X1
b=Binding('a'*64,1,0,'secure',3,0x1000,0x1010,FIXTURE_LDR_W0_X1,0xf9010004,FIXTURE_ESR)
e=Event(b.image_sha256,b.request_id,b.cpu,b.view,3,3,'synchronous',b.load_pc,b.address,b.load_instruction,b.expected_esr,True,False,True)
cases=0
def check(binding,event,expected):
 global cases
 before=asdict(event) if type(event) is Event else event
 m=Model(binding);d=m.classify(event);assert d.classification==expected,(binding,event,d)
 assert not any((d.hardware_admitted,d.runtime_admitted,d.physical_complete,d.recovery_performed))
 assert (asdict(event) if type(event) is Event else event)==before
 assert m.classify(e).classification=='DELEGATE_PREVIOUS'
 assert m.classify(e).reasons==('CONSUMED',)
 cases+=1
check(b,e,'MOCK_MATCH_ONLY')
check(replace(b,view='nonsecure'),replace(e,view='nonsecure'),'MOCK_MATCH_ONLY')
for field,values in {
 'image_sha256':['b'*64,'',None], 'request_id':[0,2,True,-1,1<<64],
 'cpu':[1,True,-1], 'view':['nonsecure','unknown',None],
 'current_el':[1,2,True], 'handler_el':[1,2,True],
 'kind':['irq','fiq','serror','fpu','unknown',None],
 'pc':[0,0x1004,0x1010,True], 'far':[0,0xf9010000,0xf902000c,None],
 'instruction':[0,FIXTURE_LDR_W0_X1^1,True],
 'active_load':[False,1,None], 'nested_handler':[True,0,None],
 'platform_recoverable_claim':[False,1,None]
}.items():
 for value in values:check(b,replace(e,**{field:value}),'DELEGATE_PREVIOUS')
for bit in range(64):check(b,replace(e,esr=e.esr^(1<<bit)),'DELEGATE_PREVIOUS')
for field,values in {
 'image_sha256':['A'*64,'x'*64,''], 'request_id':[0,True,-1,1<<64],
 'cpu':[1,False], 'view':['unknown',None], 'current_el':[1,True],
 'load_pc':[0,0x1001,-1,True], 'recovery_pc':[0,0x1000,0x1011,True,1<<64],
 'load_instruction':[0,True], 'address':[0xf9010000,0xf902000c,True],
 'expected_esr':[0,True,FIXTURE_ESR^0x400]
}.items():
 for value in values:check(replace(b,**{field:value}),e,'DELEGATE_PREVIOUS')
for value in [None,{},True]:check(value,e,'DELEGATE_PREVIOUS');check(b,value,'DELEGATE_PREVIOUS')
# Mixed unrelated/nested/invalid-FAR cases must remain delegated even when most labels match.
for kind in ['irq','fiq','serror','fpu']:
 for nested in [False,True]:
  for far in [e.far,e.far+4]:check(b,replace(e,kind=kind,nested_handler=nested,far=far),'DELEGATE_PREVIOUS')
print(f'PASS {cases} synthetic declaration cases; no recovery performed')
