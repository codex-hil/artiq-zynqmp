#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read-only synthetic view of audited sync slots; no handler/MMIO/frame write."""
from dataclasses import dataclass
import re,struct
from gic_fault_admission_model import Model,uint
from gic_saved_frame_model import valid_frame_binding
LAYOUT_ELF_SHA256='29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3'
SLOTS=((29,0),(30,8),(18,16),(19,24),(16,32),(17,40),(14,48),(15,56),(12,64),(13,72),(10,80),(11,88),(8,96),(9,104),(6,112),(7,120),(4,128),(5,136),(2,144),(3,152),(0,160),(1,168))

@dataclass(frozen=True)
class Banked:
 image_sha256:str
 cpu:int
 view:str
 handler_el:int
 elr:int
 spsr:int
 same_stack_claim:bool
 kind:str='synthetic'

@dataclass(frozen=True)
class View:
 raw:bytes
 saved_sp:int
 x:tuple[int|None,...]
 elr:int|None
 spsr:int|None
 interrupted_sp:int|None
 missing_registers:tuple[str,...]

@dataclass(frozen=True)
class Proposal:
 classification:str
 target:int|None
 view:View|None
 reasons:tuple[str,...]
 hardware_admitted:bool=False
 runtime_admitted:bool=False
 physical_complete:bool=False
 recovery_performed:bool=False
 handler_installed:bool=False

def valid_banked(b):
 return (type(b) is Banked and type(b.kind) is str and b.kind=='synthetic'
  and type(b.image_sha256) is str and re.fullmatch('[0-9a-f]{64}',b.image_sha256) is not None
  and type(b.cpu) is int and b.cpu==0 and type(b.handler_el) is int and b.handler_el==3
  and type(b.view) is str and b.view in ('secure','nonsecure')
  and uint(b.elr,64) and uint(b.spsr,64) and type(b.same_stack_claim) is bool)

def decode(raw,saved_sp,banked=None,layout_elf_sha256=LAYOUT_ELF_SHA256):
 if type(layout_elf_sha256) is not str or layout_elf_sha256!=LAYOUT_ELF_SHA256:return None
 if type(raw) is not bytes or len(raw)!=176:return None
 if not uint(saved_sp,64) or saved_sp==0 or saved_sp%16 or saved_sp+176>=(1<<64):return None
 if banked is not None and not valid_banked(banked):return None
 x=[None]*31
 for register,offset in SLOTS:x[register]=struct.unpack_from('<Q',raw,offset)[0]
 same=banked is not None and banked.same_stack_claim and banked.spsr&31==13
 return View(raw,saved_sp,tuple(x),None if banked is None else banked.elr,None if banked is None else banked.spsr,
  saved_sp+176 if same else None,tuple('x'+str(i) for i in range(20,29)))

class FrameReader:
 def __init__(self,binding):self._binding=binding;self._used=False
 def propose(self,event,raw,saved_sp,banked=None,layout_elf_sha256=LAYOUT_ELF_SHA256):
  def refuse(*why,view=None):return Proposal('DELEGATE_PREVIOUS',None,view,tuple(why))
  if self._used:return refuse('CONSUMED')
  self._used=True
  b=self._binding
  if not valid_frame_binding(b):return refuse('INVALID_BINDING')
  v=decode(raw,saved_sp,banked,layout_elf_sha256)
  if v is None:return refuse('INVALID_FRAME_OR_CONTEXT')
  if banked is None:return refuse('MISSING_BANKED_CONTEXT',view=v)
  if (banked.image_sha256!=b.code.image_sha256 or banked.cpu!=b.fault.cpu or banked.view!=b.fault.view or v.elr!=b.code.load
    or v.interrupted_sp is None or v.x[1]!=b.fault.address or v.x[2]!=b.private_output or v.x[30]!=b.caller_return):return refuse('CONTEXT_OR_SLOTS_MISMATCH',view=v)
  decision=Model(b.fault).classify(event)
  if decision.classification!='MOCK_MATCH_ONLY':return refuse(*decision.reasons,view=v)
  return Proposal('MOCK_CONTINUATION_PROPOSAL',b.code.recovery,v,('SYNTHETIC_CAPTURE_ONLY','LAYOUT_ID_IS_NOT_LIVE_IMAGE_ID','NO_HANDLER_OR_BANKED_REGISTER_WRITE','NO_RECOVERY_OR_BUS_COMPLETION_PROOF'))
