#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Virtual snapshot transformation ONLY, not a BSP frame or installed handler."""
from dataclasses import dataclass,replace
import re,struct
from gic_fault_admission_model import Binding,Event,Model,uint,valid_binding
WORDS=(0xaa0003e2,0xd2800081,0xf2bf2021,0xb9400020,0xb9000040,0x52800000,0xd65f03c0,0x52800040,0xd65f03c0)

@dataclass(frozen=True)
class Code:
 image_sha256:str
 entry:int
 load:int
 recovery:int
 end:int
 text:bytes

@dataclass(frozen=True)
class Snapshot:
 x:tuple[int,...]
 sp:int
 elr:int
 spsr:int
 q:tuple[int,...]
 fpcr:int
 fpsr:int
 output:bytes

@dataclass(frozen=True)
class FrameBinding:
 fault:Binding
 code:Code
 private_output:int
 private_ram_begin:int
 private_ram_end:int
 caller_return:int
 caller_text_begin:int
 caller_text_end:int

@dataclass(frozen=True)
class Outcome:
 classification:str
 snapshot:object
 reasons:tuple[str,...]
 modeled_elr_changed:bool=False
 hardware_admitted:bool=False
 runtime_admitted:bool=False
 physical_complete:bool=False
 recovery_performed:bool=False

def valid_code(c):
 return (type(c) is Code and type(c.image_sha256) is str and re.fullmatch('[0-9a-f]{64}',c.image_sha256) is not None
  and all(uint(getattr(c,k),64) for k in ('entry','load','recovery','end'))
  and c.entry!=0 and c.entry%4==0 and c.load==c.entry+12 and c.recovery==c.entry+28 and c.end==c.entry+36
  and type(c.text) is bytes and c.text==struct.pack('<9I',*WORDS))

def valid_snapshot(f):
 return (type(f) is Snapshot and type(f.x) is tuple and len(f.x)==31 and all(uint(v,64) for v in f.x)
  and all(uint(getattr(f,k),64) for k in ('sp','elr','spsr'))
  and type(f.q) is tuple and len(f.q)==32 and all(uint(v,128) for v in f.q)
  and uint(f.fpcr,32) and uint(f.fpsr,32) and type(f.output) is bytes and len(f.output)==4)

def valid_frame_binding(b):
 if type(b) is not FrameBinding or not valid_binding(b.fault) or not valid_code(b.code):return False
 if not all(uint(getattr(b,k),64) for k in ('private_output','private_ram_begin','private_ram_end','caller_return','caller_text_begin','caller_text_end')):return False
 c=b.code;f=b.fault
 # Ranges are synthetic declarations, NOT verified mappings or code ownership.
 return (f.image_sha256==c.image_sha256 and f.load_pc==c.load and f.recovery_pc==c.recovery
  and b.private_ram_begin<=b.private_output and b.private_output+4<=b.private_ram_end
  and b.private_output!=0 and b.private_output%4==0
  and b.caller_text_begin<=b.caller_return<b.caller_text_end and b.caller_return%4==0
  and not (c.entry<=b.caller_return<c.end)
  and not (b.private_ram_begin<c.end and c.entry<b.private_ram_end)
  and not (b.private_ram_begin<0xf9200000 and 0xf9000000<b.private_ram_end))

class FrameModel:
 def __init__(self,binding):self._binding=binding;self._used=False
 def transform(self,event,snapshot):
  def refuse(*why):return Outcome('DELEGATE_PREVIOUS',snapshot,tuple(why))
  if self._used:return refuse('CONSUMED')
  self._used=True
  b=self._binding;f=snapshot
  if not valid_frame_binding(b):return refuse('INVALID_FRAME_BINDING')
  if not valid_snapshot(f):return refuse('INVALID_SNAPSHOT')
  # Verify the snapshot corresponds to the exact load ABI and declared caller.
  if f.elr!=b.code.load or f.sp%16 or f.sp==0 or f.x[1]!=b.fault.address or f.x[2]!=b.private_output or f.x[30]!=b.caller_return:return refuse('SNAPSHOT_ABI_MISMATCH')
  # Narrow opaque saved-mode fixture only; not a generic PSTATE validity check.
  if f.spsr&31!=13:return refuse('SAVED_MODE_FIXTURE_MISMATCH')
  decision=Model(b.fault).classify(event)
  if decision.classification!='MOCK_MATCH_ONLY':return refuse(*decision.reasons)
  # Copy immutable virtual data. No exception register/frame or output is written.
  return Outcome('MOCK_ELR_EDIT_ONLY',replace(f,elr=b.code.recovery),decision.reasons,True)
