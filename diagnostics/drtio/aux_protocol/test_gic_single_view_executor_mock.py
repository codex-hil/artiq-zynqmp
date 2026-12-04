#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""S10 synthetic-only step/exhaustive failure tests; no device operations."""
import json,os
from pathlib import Path
from gic_single_view_model import plan,v
from gic_single_view_executor_mock import Executor,Unavailable
checks=[];failure_variants=0

def run(view,typer,*,fail_at=None,mode=None,change=None,blocked=False):
 calls=[];turn=0;network=worker=0;holder={}
 def common(op):
  assert op.view==view and network==worker==turn
  assert holder['x'].step()=='BUSY' and holder['x'].peek() is None
  assert holder['x'].peek(True) is None
  calls.append(op)
  if fail_at==len(calls)-1:
   if mode=='unavailable':raise Unavailable()
   if mode=='cancel':raise KeyboardInterrupt()
   if mode=='bool':return True
   raise OSError('synthetic read failure')
  return None
 def context(op):
  bad=common(op)
  if bad is not None:return bad
  return {'cpu':0,'current_el':3,'daif':128 if change=='end-context' and op.role=='end' else 0,'provenance':'declared','reference':'SYNTHETIC '+op.bookend+op.role}
 def read(op):
  bad=common(op)
  if bad is not None:return bad
  assert op.address not in v.FORBIDDEN
  if view=='nonsecure':assert op.address!=v.CPU+0x1c
  raw=typer if op.address==v.DIST+4 else (op.address^0x10203040)&0xffffffff
  if change=='geometry-end' and op.role=='geometry-end':raw^=1
  if change=='payload' and op.bookend=='after' and op.address==v.CPU:raw^=1
  return raw
 x=Executor(view,typer,context,read);holder['x']=x
 while x.state in ('RUNNING','COMPARE'):
  turn+=1;network+=1;worker+=1;assert turn<4000
  before=len(calls);gate=blocked and turn%5<2
  try:x.step(gate)
  except KeyboardInterrupt:assert mode=='cancel'
  assert len(calls)-before<=1
  if gate:assert len(calls)==before
 if fail_at is None and change is None:
  assert x.state=='DONE' and calls==list(plan(view,typer))
  r=x.peek();assert r['other_view']=='UNAVAILABLE' and not any(r[k] for k in ('hardware_admitted','runtime_admitted','physical_complete'))
  r['hardware_admitted']=True;assert x.peek()['hardware_admitted'] is False
  assert x.peek(True) is None and x.state=='WITHDRAWN'
 else:
  assert x.state in ('FAULT','INCOMPLETE') and x.peek() is None
  if fail_at is not None:assert calls==list(plan(view,typer))[:fail_at+1]
 before=len(calls)
 for i in range(3):assert x.peek() is None;x.step()
 assert len(calls)==before
 return len(calls)

for view in ('secure','nonsecure'):
 for typer in range(32):run(view,typer,blocked=True);checks.append('geometry-budget-'+view+str(typer))
 for typer in (0,6,31):
  for index,op in enumerate(plan(view,typer)):
   for mode in ('error','unavailable','bool'):
    run(view,typer,fail_at=index,mode=mode);failure_variants+=1
  checks.append('all-failure-boundaries-'+view+str(typer))
 for change in ('end-context','geometry-end','payload'):
  run(view,6,change=change);checks.append('changed-'+view+change)
 run(view,6,fail_at=2,mode='cancel');checks.append('cancel-'+view)
# Permanent busy never executes callbacks, even when peeking.
def forbidden(op):raise AssertionError('unexpected callback')
x=Executor('secure',6,forbidden,forbidden)
for i in range(100):assert x.step(True)=='RUNNING' and x.peek() is None
assert x.callback_count==0;checks.append('permanent-busy')
r={'status':'SINGLE_VIEW_RAM_EXECUTOR_SYNTHETIC_CONTROLS_PASS','control_groups':len(checks),'failure_variants':failure_variants,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'limits':['Python RAM model only; constructor allocates bounded plan outside polling','One callback or one raw-word comparison per turn, no device backend or real-time byte/stack claim','No rearm API; terminal faults/withdrawal stop all callbacks','No bank/context/identity/time authentication or physical IRQ/network proof']}
out=Path(os.environ['GRAVIQ_ARTIFACTS']);(out/'qualification.json').write_text(json.dumps(r,indent=2)+'\n');print(r['status'],len(checks),failure_variants)
