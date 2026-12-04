#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""RAM-callback single-view executor model. No MMIO/backend or deployment API."""
from gic_single_view_model import plan,context_value,v

class Unavailable(Exception):pass

class Executor:
 def __init__(self,view,typer,context,read):
  v.require(callable(context) and callable(read),'RAM callbacks required')
  self._plan=plan(view,typer);self._view=view;self._typer=typer
  self._context=context;self._read=read;self._active=False;self._position=0
  self._state='RUNNING';self._error=None;self._calls=0
  self._payload={'before':{},'after':{}};self._contexts={}
  self._addresses=tuple(op.address for op in self._plan if op.bookend=='before' and op.kind=='read' and op.role!='geometry-end')
  self._comparison=0;self._result=None
 @property
 def state(self):return self._state
 @property
 def callback_count(self):return self._calls
 def _fail(self,reason,state='FAULT'):
  self._state=state;self._error=reason;self._result=None
 def step(self,worker_blocked=False):
  if self._active:return 'BUSY'
  v.require(type(worker_blocked) is bool,'boolean worker gate required')
  if worker_blocked:
   if self._state=='DONE':self._fail('WORKER_BLOCKED','WITHDRAWN')
   return self._state
  if self._state=='COMPARE':
   # One raw-word comparison per turn; never mixed with a callback.
   if self._contexts[('before','begin')]!=self._contexts[('after','begin')]:self._fail('BOOKEND_CONTEXT_CHANGED');return self._state
   address=self._addresses[self._comparison]
   if self._payload['before'][address]!=self._payload['after'][address]:self._fail('PAYLOAD_CHANGED');return self._state
   self._comparison+=1
   if self._comparison==len(self._addresses):
    self._state='DONE';self._result={'status':'MOCK_SINGLE_VIEW_STABLE','selected_view':self._view,'other_view':'UNAVAILABLE','payload_words':len(self._addresses),'callback_count':self._calls,'hardware_admitted':False,'runtime_admitted':False,'physical_complete':False}
   return self._state
  if self._state!='RUNNING':return self._state
  op=self._plan[self._position];self._active=True
  try:
   self._calls+=1
   if op.kind=='context':
    context=context_value(self._context(op));self._contexts[(op.bookend,op.role)]=context
    if op.role=='end' and context!=self._contexts[(op.bookend,'begin')]:raise ValueError('ENDING_CONTEXT_CHANGED')
   else:
    raw=v.uint(self._read(op),32,'raw RAM word')
    if op.role.startswith('geometry-') and raw!=self._typer:raise ValueError('TYPER_CHANGED')
    if op.role!='geometry-end':self._payload[op.bookend][op.address]=raw
   self._position+=1
   if self._position==len(self._plan):self._state='COMPARE'
  except Unavailable:self._fail('SELECTED_CONTEXT_OR_WORD_UNAVAILABLE','INCOMPLETE')
  except Exception as error:self._fail(type(error).__name__+': '+str(error))
  except BaseException:
   self._fail('CANCELLED');raise
  finally:self._active=False
  return self._state
 def peek(self,worker_blocked=False):
  if self._active:return None
  v.require(type(worker_blocked) is bool,'boolean worker gate required')
  if worker_blocked and self._state=='DONE':self._fail('WORKER_BLOCKED','WITHDRAWN')
  return dict(self._result) if self._state=='DONE' else None
