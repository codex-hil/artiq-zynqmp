#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Independent value-mapping checks for synthetic-only v1 conversion."""
import argparse,copy,importlib.util,json,subprocess,sys
from pathlib import Path
s=importlib.util.spec_from_file_location('converter',Path(__file__).with_name('convert-gic-synthetic-v2.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)

def fixture(typer,seed):
 banks=[];count=m.v.irq_count(typer)
 for vi,view in enumerate(('secure','nonsecure')):
  d={'ctlr':seed,'typer':typer}
  for key,perword in (('enable',32),('group',32),('priority',4),('target',4),('config',16)):
   d[key]=[((i+1)*0x1020304+seed+vi)&0xffffffff for i in range((count+perword-1)//perword)]
  if count%32:d['enable'][-1]&=(1<<(count%32))-1
  banks.append({'view':view,'cpu':0,'current_el':3,'daif':seed,'view_provenance':'SYNTHETIC ONLY','ctlr':seed,'pmr':seed,'bpr':seed%8,'abpr':(seed+1)%8,'rpr':seed,'distributor':d,'read_addresses':sorted(m.v.addresses(count),reverse=True)})
 return {'schema':'gic400-snapshot-v1','kind':'synthetic','capture_id':'SYNTHETIC_CONVERSION','board_serial':'210383B7F02DA','image_sha256':'a'*64,'cpu':0,'canonical_lease':'/home/codex-hil/.cache/genesys-210383B7F02DA.lock','transport':'SYNTHETIC RAM','started_utc':'2026-12-04T00:00:00Z','ended_utc':'2026-12-04T00:00:01Z','before':{'banks':banks},'after':{'banks':copy.deepcopy(banks)}}
checks=[]
for typer in range(32):
 for seed in (1,173):
  f=fixture(typer,seed);before=copy.deepcopy(f)
  converted,result,receipt=m.convert(f,'a'*64);assert f==before
  assert converted['kind']=='synthetic' and receipt['new_observations']==0
  assert not any(result[k] for k in ('physical_complete','hardware_admitted','runtime_admitted'))
  assert len(receipt['uninterpreted_source_values'])==2
  for phase in ('before','after'):
   for source,target in zip(f[phase]['banks'],converted[phase]):
    by_address={r['address']:r for r in target['records']}
    # Independent field->address mapping, deliberately bypass converter.words.
    expected={m.v.DIST:source['distributor']['ctlr'],m.v.DIST+4:typer}
    for key,addr in (('ctlr',m.v.CPU),('pmr',m.v.CPU+4),('bpr',m.v.CPU+8),('abpr',m.v.CPU+0x1c),('rpr',m.v.CPU+0x14)):expected[addr]=source[key]
    for key,base in (('enable',m.v.DIST+0x100),('group',m.v.DIST+0x80),('priority',m.v.DIST+0x400),('target',m.v.DIST+0x800),('config',m.v.DIST+0xc00)):
     for index,value in enumerate(source['distributor'][key]):expected[base+4*index]=value
    assert set(by_address)==set(expected)
    for addr,value in expected.items():
     record=by_address[addr]
     if source['view']=='nonsecure' and addr==m.v.CPU+0x1c:
      assert record['state']=='unavailable' and record['raw'] is None
      assert any(item['phase']==phase and item['source_raw']==value for item in receipt['uninterpreted_source_values'])
     else:
      assert record['raw']==value
      if source['view']=='nonsecure' and addr!=m.v.DIST+4:assert record['state']=='filtered' and record['known_mask']==0
  checks.append('mapping-'+str(typer)+'-'+str(seed))
base=fixture(6,173)
for name,change in {
 'real-capture-refused':lambda f:f.update(kind='capture'),
 'image-mismatch':lambda f:f.update(image_sha256='b'*64),
 'missing-bank':lambda f:f['before']['banks'].pop(),
 'unstable-v1':lambda f:f['after']['banks'][0].update(pmr=0),
 'duplicate-read':lambda f:f['before']['banks'][0]['read_addresses'].append(m.v.CPU),
 'truncated-priority':lambda f:f['before']['banks'][0]['distributor']['priority'].pop(),
 'admission-override':lambda f:f.update(hardware_admitted=True),
}.items():
 f=copy.deepcopy(base);change(f)
 try:m.convert(f,'a'*64)
 except (ValueError,TypeError,KeyError):checks.append(name)
 else:raise AssertionError('unsafe conversion accepted: '+name)
input_file=a.output/'synthetic-v1.json';input_file.write_text(json.dumps(base)+'\n')
command=[sys.executable,str(Path(__file__).with_name('convert-gic-synthetic-v2.py')),str(input_file),'--expected-image-sha256','a'*64,'--output',str(a.output/'converted')]
cp=subprocess.run(command,capture_output=True,text=True);assert cp.returncode==0,cp.stderr
r=json.loads((a.output/'converted/conversion.json').read_text());assert r['new_observations']==0 and 'source_file_sha256' in r;checks.append('cli')
cp=subprocess.run(command,capture_output=True,text=True);assert cp.returncode!=0;checks.append('existing-output-refused')
(a.output/'report.json').write_text(json.dumps({'status':'SYNTHETIC_CONVERSION_CONTROLS_PASS','checks':len(checks),'controls':checks,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False},indent=2)+'\n');print('PASS',len(checks))
