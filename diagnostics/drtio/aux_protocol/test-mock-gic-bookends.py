#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Mock orchestration controls; no hardware or real capture timestamps."""
import argparse,importlib.util,json
from pathlib import Path
s=importlib.util.spec_from_file_location('reader',Path(__file__).with_name('mock-gic-reader.py'))
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
checks=0
ctx=lambda phase,view:{'current_el':3,'daif':0}
for typer in (0,6,31):
 calls=[]
 def good(phase,view,address):
  calls.append((phase,view,address));return typer if address==r.v.DIST+4 else 0
 data,result=r.mock_bookends(good,image_sha256='a'*64,context=ctx)
 assert result['structurally_complete'] and result['kind']=='synthetic'
 assert not result['hardware_admitted'] and not result['runtime_admitted']
 n=len(r.v.addresses(r.v.irq_count(typer)))
 assert len(calls)==4*n and len(set(calls))==4*n
 assert data['before']==data['after'] and data['before'] is not data['after']
 checks+=1
 # Every failure boundary in all four reads must stop callback activity exactly.
 for boundary in range(len(calls)):
  seen=[]
  def failed(phase,view,address):
   seen.append((phase,view,address))
   if len(seen)-1==boundary:raise OSError('synthetic failure')
   return typer if address==r.v.DIST+4 else 0
  try:r.mock_bookends(failed,image_sha256='a'*64,context=ctx)
  except OSError:pass
  else:raise AssertionError('partial result returned')
  assert seen==calls[:boundary+1];checks+=1
# Each register class must be compared across independently collected bookends.
for address in (r.v.CPU,r.v.CPU+4,r.v.CPU+8,r.v.CPU+0x1c,r.v.CPU+0x14,r.v.DIST,r.v.DIST+4,r.v.DIST+0x100,r.v.DIST+0x80,r.v.DIST+0x400,r.v.DIST+0x800,r.v.DIST+0xc00):
 for changed_view in ('secure','nonsecure'):
  def changed(phase,view,addr):
   value=6 if addr==r.v.DIST+4 else 0
   return value+1 if phase=='after' and view==changed_view and addr==address else value
  try:r.mock_bookends(changed,image_sha256='a'*64,context=ctx)
  except ValueError:checks+=1
  else:raise AssertionError('unstable register accepted')
for key,value in (('daif',128),('current_el',1)):
 def changed_ctx(phase,view):return dict(ctx(phase,view),**({key:value} if phase=='after' else {}))
 try:r.mock_bookends(lambda phase,view,addr:6 if addr==r.v.DIST+4 else 0,image_sha256='a'*64,context=changed_ctx)
 except ValueError:checks+=1
 else:raise AssertionError('unstable context accepted')
a.output.parent.mkdir(parents=True,exist_ok=True)
a.output.write_text(json.dumps({'status':'PASS','checks':checks,'hardware_admitted':False,'runtime_admitted':False,'limitations':'Mock only; identical bookends do not exclude ABA; no real backend, timestamps, context authentication or lease acquisition'},indent=2)+'\n')
print('PASS',checks)
