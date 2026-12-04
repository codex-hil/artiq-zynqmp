#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Synthetic provenance fixtures; no promotion to physical completeness."""
import argparse,copy,importlib.util,json,subprocess,sys
from pathlib import Path
s=importlib.util.spec_from_file_location('v2',Path(__file__).with_name('validate-gic-manifest-v2.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)

def fixture(typer=6):
 banks=[]
 for view in ('secure','nonsecure'):
  records=[]
  for addr in sorted(m.v.addresses(m.v.irq_count(typer))):
   state='measured';raw=typer if addr==m.v.DIST+4 else 0;alias=None;mask=0xffffffff
   if addr==m.v.CPU+0x1c:
    if view=='secure':state='aliased';alias={'view':'nonsecure','address':m.v.CPU+8}
    else:state='unavailable';raw=None;mask=0
   if view=='nonsecure' and addr==m.v.DIST+0x100:state='filtered';mask=0
   records.append({'address':addr,'state':state,'raw':raw,'known_mask':mask,'alias_of':alias,'reason':'SYNTHETIC ONLY'})
  banks.append({'view':view,'context':{'cpu':0,'current_el':3,'daif':0,'provenance':'declared','reference':'SYNTHETIC context'},'transport':{'method':'mock','cpu_bank':'cpu0','security_view':view,'reference':'SYNTHETIC transport'},'records':records})
 return {'schema':'gic-provenance-v2','kind':'synthetic','capture_id':'SYNTHETIC ONLY','board_serial':'210383B7F02DA','cpu':0,'image_sha256':'a'*64,'canonical_lease':'/home/codex-hil/.cache/genesys-210383B7F02DA.lock','before':banks,'after':copy.deepcopy(banks)}

def record(f,view,addr):return next(r for r in f['before'][view]['records'] if r['address']==addr)
checks=[]
for typer in range(32):
 f=fixture(typer);r=m.validate(f);assert r['bookends_equal'] and not r['physical_complete'] and not r['hardware_admitted'];checks.append('geometry-'+str(typer))
base=fixture()
mutations={
 'fabricated-unavailable-zero':lambda f:record(f,1,m.v.CPU+0x1c).update(raw=0),
 'filtered-full-mask':lambda f:record(f,1,m.v.DIST+0x100).update(known_mask=0xffffffff),
 'unknown-context':lambda f:f['before'][0]['context'].update(provenance='unknown',current_el=None,daif=None),
 'unknown-bank':lambda f:f['before'][0]['transport'].update(cpu_bank='unknown'),
 'unknown-security':lambda f:f['before'][0]['transport'].update(security_view='unknown'),
 'relabeled-security':lambda f:f['before'][0]['transport'].update(security_view='nonsecure'),
 'live-backend-claim':lambda f:f['before'][0]['transport'].update(method='jtag-live'),
 'alias-as-direct':lambda f:record(f,0,m.v.CPU+0x1c).update(state='measured',alias_of=None),
 'nonsecure-abpr-as-direct':lambda f:record(f,1,m.v.CPU+0x1c).update(state='measured',raw=0,known_mask=0xffffffff),
 'wrong-alias-target':lambda f:record(f,0,m.v.CPU+0x1c).update(alias_of={'view':'secure','address':m.v.CPU+8}),
 'missing-record':lambda f:f['before'][0]['records'].pop(),
 'duplicate-record':lambda f:f['before'][0]['records'].append(copy.deepcopy(f['before'][0]['records'][0])),
 'boolean-raw':lambda f:record(f,0,m.v.CPU).update(raw=True),
 'boolean-mask':lambda f:record(f,0,m.v.CPU).update(known_mask=True),
 'wrong-schema':lambda f:f.update(schema='gic400-snapshot-v1'),
 'caller-complete-override':lambda f:f.update(physical_complete=True),
 'no-lease':lambda f:f.pop('canonical_lease'),
 'unknown-context-with-values':lambda f:f['before'][0]['context'].update(provenance='unknown'),
 'geometry-mismatch':lambda f:record(f,0,m.v.DIST+4).update(raw=31),
}
for addr in m.v.FORBIDDEN:
 mutations['forbidden-'+hex(addr)]=lambda f,addr=addr:f['before'][0]['records'][0].update(address=addr)
for name,change in mutations.items():
 f=copy.deepcopy(base);change(f)
 try:m.validate(f)
 except (ValueError,TypeError,KeyError):checks.append(name)
 else:raise AssertionError('unsafe manifest accepted: '+name)
# No fabricated zero for an entirely inaccessible view: only null TYPER survives.
f=copy.deepcopy(base);b=f['before'][1]
b['context'].update(provenance='unknown',current_el=None,daif=None)
b['transport'].update(cpu_bank='unknown',security_view='unknown')
b['records']=[{'address':m.v.DIST+4,'state':'unavailable','raw':None,'known_mask':0,'alias_of':None,'reason':'No view available: SYNTHETIC'}]
f['after']=copy.deepcopy(f['before']);r=m.validate(f)
assert r['summaries']['before'][1]['geometry_slots'] is None and not r['physical_complete'];checks.append('unknown-view-explicitly-incomplete')
# A well-formed measured zero, or external file kind, NEVER authenticates state.
for kind in ('synthetic','unverified-file'):
 f=copy.deepcopy(base);f['kind']=kind;r=m.validate(f)
 assert not any(r[k] for k in ('physical_complete','hardware_admitted','runtime_admitted'));checks.append('no-promotion-'+kind)
f=copy.deepcopy(base);f['after'][0]['records'][0]['raw']^=1;r=m.validate(f)
assert not r['bookends_equal'] and not r['physical_complete'];checks.append('unstable-evidence')
path=a.output/'synthetic-manifest.json';path.write_text(json.dumps(base)+'\n')
cp=subprocess.run([sys.executable,str(Path(__file__).with_name('validate-gic-manifest-v2.py')),str(path),'--output',str(a.output/'validation.json')],capture_output=True,text=True)
assert cp.returncode==0 and json.loads((a.output/'validation.json').read_text())['physical_complete'] is False;checks.append('file-cli')
for label,raw in [('duplicate-json','{"schema":1,"schema":2}'),('oversized-file',' '*(2*1024*1024+1))]:
 path=a.output/(label+'.json');path.write_text(raw)
 out=a.output/(label+'-result.json')
 cp=subprocess.run([sys.executable,str(Path(__file__).with_name('validate-gic-manifest-v2.py')),str(path),'--output',str(out)],capture_output=True,text=True)
 assert cp.returncode==2 and json.loads(out.read_text())['physical_complete'] is False
 checks.append(label)
(a.output/'report.json').write_text(json.dumps({'status':'SYNTHETIC_V2_PROVENANCE_CONTROLS_PASS','checks':len(checks),'controls':checks,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False},indent=2)+'\n')
print('PASS',len(checks))
