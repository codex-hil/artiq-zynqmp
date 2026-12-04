#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Synthetic-only address/trace planner and semantic comparison; no I/O backend."""
from dataclasses import dataclass
import importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('v2',Path(__file__).with_name('validate-gic-manifest-v2.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m);v=m.v
@dataclass(frozen=True)
class Operation:
 bookend:str
 kind:str
 view:str
 role:str
 address:int|None=None

def plan(view,typer):
 v.require(type(view) is str and view in ('secure','nonsecure'),'exactly one known view required')
 count=v.irq_count(v.uint(typer,32,'TYPER'))
 addresses=v.addresses(count)-{v.DIST+4}
 if view=='nonsecure':addresses.remove(v.CPU+0x1c)
 operations=[]
 for phase in ('before','after'):
  operations.append(Operation(phase,'context',view,'begin'))
  operations.append(Operation(phase,'read',view,'geometry-begin',v.DIST+4))
  for address in sorted(addresses):
   v.require(address not in v.FORBIDDEN,'forbidden address')
   operations.append(Operation(phase,'read',view,'alias-payload' if address==v.CPU+0x1c else 'payload',address))
  operations.append(Operation(phase,'read',view,'geometry-end',v.DIST+4))
  operations.append(Operation(phase,'context',view,'end'))
 return tuple(operations)

def context_value(ctx):
 m.fields(ctx,'cpu current_el daif provenance reference','context envelope')
 m.text(ctx['reference'],'context reference')
 v.require(type(ctx['cpu']) is int and ctx['cpu']==0,'CPU0 context required')
 v.require(ctx['provenance']=='declared','unknown ending context')
 v.require(type(ctx['current_el']) is int and ctx['current_el'] in (1,2,3),'invalid EL')
 v.uint(ctx['daif'],64,'DAIF')
 return (ctx['cpu'],ctx['current_el'],ctx['daif'],ctx['provenance'])

def semantic(bank):
 return (bank['view'],context_value(bank['context']),
  tuple((key,bank['transport'][key]) for key in ('method','cpu_bank','security_view')),
  tuple((r['address'],r['state'],r['raw'],r['known_mask'],None if r['alias_of'] is None else tuple(sorted(r['alias_of'].items()))) for r in sorted(bank['records'],key=lambda r:r['address'])))

def compare(data,view,*,expected_image_sha256,ending_contexts=None,typer_rechecks=None):
 v.require(type(view) is str and view in ('secure','nonsecure'),'one view required')
 m.validate(data)
 v.require(data['kind']=='synthetic','model accepts synthetic data only')
 v.require(data['image_sha256']==expected_image_sha256,'image declaration mismatch')
 selected={};reasons=[]
 for phase in ('before','after'):
  bank=next(b for b in data[phase] if b['view']==view);other=next(b for b in data[phase] if b['view']!=view)
  v.require(bank['transport']['method']=='mock','no live transport binding')
  v.require(len(other['records'])==1 and other['records'][0]['address']==v.DIST+4 and other['records'][0]['state']=='unavailable','other view must remain unavailable')
  v.require(other['context']['provenance']=='unknown' and other['transport']['cpu_bank']=='unknown' and other['transport']['security_view']=='unknown','no invented other-view context')
  v.require(next(r for r in bank['records'] if r['address']==v.DIST+4)['state']=='measured','selected geometry must be available')
  selected[phase]=bank
 if ending_contexts is None or typer_rechecks is None:
  reasons.append('MISSING_END_CONTEXT_OR_GEOMETRY_CHECK')
 else:
  m.fields(ending_contexts,'before after','ending contexts');m.fields(typer_rechecks,'before after','TYPER checks')
  for phase,bank in selected.items():
   if context_value(bank['context'])!=context_value(ending_contexts[phase]):reasons.append(phase+':CONTEXT_CHANGED')
   raw=next(r['raw'] for r in bank['records'] if r['address']==v.DIST+4)
   if raw!=v.uint(typer_rechecks[phase],32,'TYPER recheck'):reasons.append(phase+':TYPER_CHANGED')
 equal=semantic(selected['before'])==semantic(selected['after'])
 if not equal:reasons.append('PAYLOAD_OR_CONTEXT_CHANGED')
 stable=not reasons
 return {'status':'MOCK_STABLE_PAYLOAD' if stable else 'MOCK_INCOMPLETE_OR_UNSTABLE','selected_view':view,'semantic_equal':equal,'mock_stable':stable,'reasons':reasons,'hardware_admitted':False,'runtime_admitted':False,'physical_complete':False,'limitations':['Synthetic declarations only; no bank/identity/time authentication','Reference/reason strings are excluded from payload equality, preserved in input','Matching samples do not exclude intervening changes; no live callbacks or transport']}
