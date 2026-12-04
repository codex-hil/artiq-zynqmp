#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Run on S10: explicit synthetic single-view trace/semantic controls."""
import copy,json,os
from pathlib import Path
from gic_single_view_model import plan,compare,m,v

def fixture(view,typer):
 banks=[]
 for bank_view in ('secure','nonsecure'):
  selected=bank_view==view
  ctx={'cpu':0,'current_el':3 if selected else None,'daif':0 if selected else None,'provenance':'declared' if selected else 'unknown','reference':'SYNTHETIC begin'}
  transport={'method':'mock','cpu_bank':'cpu0' if selected else 'unknown','security_view':bank_view if selected else 'unknown','reference':'SYNTHETIC transport'}
  records=[]
  for addr in sorted(v.addresses(v.irq_count(typer)) if selected else {v.DIST+4}):
   state='measured' if selected else 'unavailable';raw=typer if addr==v.DIST+4 else 0;mask=0xffffffff;alias=None
   if not selected or (bank_view=='nonsecure' and addr==v.CPU+0x1c):state='unavailable';raw=None;mask=0
   elif addr==v.CPU+0x1c:state='aliased';alias={'view':'nonsecure','address':v.CPU+8}
   records.append({'address':addr,'state':state,'raw':raw,'known_mask':mask,'alias_of':alias,'reason':'SYNTHETIC before'})
  banks.append({'view':bank_view,'context':ctx,'transport':transport,'records':records})
 return {'schema':'gic-provenance-v2','kind':'synthetic','capture_id':'SYNTHETIC ONLY','board_serial':'210383B7F02DA','cpu':0,'image_sha256':'a'*64,'canonical_lease':'/home/codex-hil/.cache/genesys-210383B7F02DA.lock','before':banks,'after':copy.deepcopy(banks)}

def controls(data,view,typer):
 bank=next(b for b in data['before'] if b['view']==view)
 return dict(expected_image_sha256='a'*64,ending_contexts={phase:copy.deepcopy(bank['context']) for phase in ('before','after')},typer_rechecks={'before':typer,'after':typer})
checks=[]
for view in ('secure','nonsecure'):
 for typer in range(32):
  ops=plan(view,typer);assert isinstance(ops,tuple) and {op.view for op in ops}=={view}
  count=min(32*(typer+1),1020)
  expected={v.DIST,v.DIST+4}|{v.CPU+x for x in (0,4,8,0x14)}
  if view=='secure':expected.add(v.CPU+0x1c)
  for base,per in ((0x80,32),(0x100,32),(0x400,4),(0x800,4),(0xc00,16)):
   expected.update(v.DIST+base+4*i for i in range((count+per-1)//per))
  for phase in ('before','after'):
   one=[op for op in ops if op.bookend==phase];reads=[op.address for op in one if op.kind=='read']
   assert one[0].kind==one[-1].kind=='context'
   assert set(reads)==expected and reads.count(v.DIST+4)==2
   assert len(reads)==len(expected)+1 and not set(reads)&v.FORBIDDEN
   assert len([op for op in one if op.kind=='context'])==2
  assert len([op for op in ops if op.kind=='read'])<=1292
  f=fixture(view,typer);args=controls(f,view,typer)
  # References/timestamps/reasons can differ without changing raw data.
  for b in f['after']:
   b['context']['reference']='SYNTHETIC after context'
   b['transport']['reference']='SYNTHETIC after transport'
   for record in b['records']:record['reason']='SYNTHETIC after reason'
  assert f['before']!=f['after']
  r=compare(f,view,**args);assert r['mock_stable'] and not any(r[k] for k in ('hardware_admitted','runtime_admitted','physical_complete'));checks.append('plan-semantic-'+view+'-'+str(typer))
  # Every available payload word change must reject stability, including mask/state.
  bank=next(b for b in f['after'] if b['view']==view)
  for record in bank['records']:
   if record['raw'] is None:continue
   old=record['raw'];record['raw']^=1
   try:r=compare(f,view,**args)
   except ValueError:pass # Geometry mutation can invalidate the manifest shape.
   else:assert not r['mock_stable']
   record['raw']=old
  checks.append('all-payload-mutations-'+view+'-'+str(typer))
for view in ('secure','nonsecure'):
 f=fixture(view,6);args=controls(f,view,6)
 assert not compare(f,view,expected_image_sha256='a'*64)['mock_stable'];checks.append('missing-checks-'+view)
 for phase in ('before','after'):
  changed=copy.deepcopy(args);changed['ending_contexts'][phase]['daif']=128
  assert not compare(f,view,**changed)['mock_stable'];checks.append('context-end-'+phase+view)
  changed=copy.deepcopy(args);changed['typer_rechecks'][phase]=7
  assert not compare(f,view,**changed)['mock_stable'];checks.append('geometry-end-'+phase+view)
 for change in ('invent-other','unknown-selected','capture-kind','image','filtered-mask'):
  bad=copy.deepcopy(f)
  selected=next(b for b in bad['after'] if b['view']==view);other=next(b for b in bad['after'] if b['view']!=view)
  if change=='invent-other':other.update(copy.deepcopy(selected));other['view']='nonsecure' if view=='secure' else 'secure'
  if change=='unknown-selected':selected['transport']['security_view']='unknown'
  if change=='capture-kind':bad['kind']='unverified-file'
  if change=='image':bad['image_sha256']='b'*64
  if change=='filtered-mask':selected['records'][0].update(state='filtered',known_mask=0)
  try:r=compare(bad,view,**args)
  except (ValueError,TypeError,KeyError):pass
  else:assert not r['mock_stable']
  checks.append(change+'-'+view)
for view,typer in (('unknown',6),('secure',True),('secure',-1),('secure',1<<32)):
 try:plan(view,typer)
 except ValueError:checks.append('invalid-plan-'+str(view)+str(typer))
 else:raise AssertionError('unsafe plan accepted')
report={'status':'SYNTHETIC_SINGLE_VIEW_PLANNER_AND_SEMANTIC_CONTROLS_PASS','control_groups':len(checks),'controls':checks,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'scope':'All32 geometries,2views, every available raw-word mutation, provenance-only differences, missing/end-context/geometry/unknown identity refusals'}
out=Path(os.environ['GRAVIQ_ARTIFACTS']);(out/'qualification.json').write_text(json.dumps(report,indent=2)+'\n');print(report['status'],len(checks))
