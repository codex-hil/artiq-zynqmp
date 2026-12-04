#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Synthetic declaration matching only. No handler, MMIO or recovery action."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Binding:
 image_sha256:str
 request_id:int
 cpu:int
 view:str
 current_el:int
 load_pc:int
 recovery_pc:int
 load_instruction:int
 address:int
 expected_esr:int

@dataclass(frozen=True)
class Event:
 image_sha256:str
 request_id:int
 cpu:int
 view:str
 current_el:int
 handler_el:int
 kind:str
 pc:int
 far:int
 instruction:int
 esr:int
 active_load:bool
 nested_handler:bool
 platform_recoverable_claim:bool

@dataclass(frozen=True)
class Decision:
 classification:str
 reasons:tuple[str,...]
 hardware_admitted:bool=False
 runtime_admitted:bool=False
 physical_complete:bool=False
 recovery_performed:bool=False

# Deliberately narrow synthetic fixture, not a generic ESR/ISA decoder.
# Same-EL AArch64 Data Abort/IL1, SEA fixture with valid FAR, read, no TTW/CM.
# A matching syndrome is NOT proof that the PE/platform is recoverable.
FIXTURE_ESR=0x96000010
FIXTURE_LDR_W0_X1=0xb9400020

def uint(value,bits):
 return type(value) is int and 0<=value<1<<bits

def valid_binding(b):
 if type(b) is not Binding:return False
 return (type(b.image_sha256) is str and re.fullmatch('[0-9a-f]{64}',b.image_sha256) is not None
  and uint(b.request_id,64) and b.request_id!=0 and type(b.cpu) is int and b.cpu==0
  and type(b.view) is str and b.view in ('secure','nonsecure')
  and type(b.current_el) is int and b.current_el==3
  and uint(b.load_pc,64) and b.load_pc!=0 and b.load_pc%4==0
  and uint(b.recovery_pc,64) and b.recovery_pc!=0 and b.recovery_pc%4==0 and b.recovery_pc!=b.load_pc
  and type(b.load_instruction) is int and b.load_instruction==FIXTURE_LDR_W0_X1
  and type(b.expected_esr) is int and b.expected_esr==FIXTURE_ESR
  # Only the RO TYPER fixture is modeled; no arbitrary address admission.
  and type(b.address) is int and b.address==0xf9010004)

class Model:
 def __init__(self,binding):
  self._binding=binding;self._used=False
 def classify(self,event):
  if self._used:return Decision('DELEGATE_PREVIOUS',('CONSUMED',))
  self._used=True  # Any exception consumes the observation; no reuse/retry.
  b=self._binding;e=event
  if not valid_binding(b):return Decision('DELEGATE_PREVIOUS',('INVALID_BINDING',))
  if type(e) is not Event:return Decision('DELEGATE_PREVIOUS',('INVALID_EVENT',))
  reasons=[]
  for name in ('request_id','cpu','current_el','handler_el','pc','far','instruction','esr'):
   if not uint(getattr(e,name),64):reasons.append('INVALID_'+name.upper())
  for name in ('active_load','nested_handler','platform_recoverable_claim'):
   if type(getattr(e,name)) is not bool:reasons.append('INVALID_'+name.upper())
  if type(e.image_sha256) is not str or e.image_sha256!=b.image_sha256:reasons.append('IMAGE')
  if type(e.view) is not str or e.view!=b.view:reasons.append('VIEW')
  if type(e.kind) is not str or e.kind!='synchronous':reasons.append('EXCEPTION_KIND')
  for name,expected in (('request_id',b.request_id),('cpu',b.cpu),('current_el',b.current_el),('handler_el',3),('pc',b.load_pc),('far',b.address),('instruction',b.load_instruction),('esr',b.expected_esr)):
   if getattr(e,name)!=expected:reasons.append(name.upper()+'_MISMATCH')
  if e.active_load is not True:reasons.append('NO_ACTIVE_LOAD')
  if e.nested_handler is not False:reasons.append('NESTED_HANDLER')
  if e.platform_recoverable_claim is not True:reasons.append('NO_RECOVERABLE_PLATFORM_CLAIM')
  if reasons:return Decision('DELEGATE_PREVIOUS',tuple(reasons))
  return Decision('MOCK_MATCH_ONLY',('DECLARATIONS_UNAUTHENTICATED','NO_RECOVERY_IMPLEMENTATION','NO_BUS_COMPLETION_BOUND'))
