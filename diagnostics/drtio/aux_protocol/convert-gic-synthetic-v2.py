#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Convert synthetic-v1 files only; never collects or promotes physical evidence."""
import argparse,hashlib,importlib.util,json,stat
from pathlib import Path
s=importlib.util.spec_from_file_location('v2',Path(__file__).with_name('validate-gic-manifest-v2.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m);v=m.v

def words(bank):
 """Map source fields to words without depending on source read-log order."""
 d=bank['distributor'];out={v.DIST:d['ctlr'],v.DIST+4:d['typer']}
 for name,offset in (('ctlr',0),('pmr',4),('bpr',8),('abpr',0x1c),('rpr',0x14)):out[v.CPU+offset]=bank[name]
 for name,offset in (('enable',0x100),('group',0x80),('priority',0x400),('target',0x800),('config',0xc00)):
  for i,word in enumerate(d[name]):out[v.DIST+offset+4*i]=word
 return out

def convert(data,expected_image):
 v.require(data.get('kind')=='synthetic','converter accepts synthetic-v1 only')
 v.validate(data,expected_image)
 manifest={key:data[key] for key in ('capture_id','board_serial','cpu','image_sha256','canonical_lease')}
 manifest.update(schema='gic-provenance-v2',kind='synthetic')
 omitted=[]
 for phase in ('before','after'):
  banks=[]
  for source in sorted(data[phase]['banks'],key=lambda b:b['view']!='secure'):
   view=source['view'];reference='SYNTHETIC v1 '+phase+'/'+view
   records=[]
   for address,raw in sorted(words(source).items()):
    state='measured';mask=0xffffffff;alias=None
    # v1 carries no trustworthy per-bit security visibility. Conservatively
    # retain raw NS words while marking all except common TYPER unknown.
    if view=='nonsecure' and address!=v.DIST+4:state='filtered';mask=0
    if address==v.CPU+0x1c:
     if view=='secure':state='aliased';alias={'view':'nonsecure','address':v.CPU+8}
     else:
      omitted.append({'phase':phase,'view':view,'address':address,'source_raw':raw,'reason':'Synthetic NS ABPR retained only as uninterpreted source metadata'})
      state='unavailable';raw=None;mask=0
    records.append({'address':address,'state':state,'raw':raw,'known_mask':mask,'alias_of':alias,'reason':reference+'; no new observation'})
   banks.append({'view':view,'context':{'cpu':source['cpu'],'current_el':source['current_el'],'daif':source['daif'],'provenance':'declared','reference':reference+'; context unauthenticated'},'transport':{'method':'mock','cpu_bank':'cpu0','security_view':view,'reference':reference+'; labels copied, not verified'},'records':records})
  manifest[phase]=banks
 result=m.validate(manifest)
 receipt={'status':'SYNTHETIC_V1_CONVERTED_WITHOUT_NEW_OBSERVATIONS','source_kind':'synthetic','output_kind':'synthetic','new_observations':0,'uninterpreted_source_values':omitted,'source_transport_declaration':data['transport'],'source_time_declarations':{key:data[key] for key in ('started_utc','ended_utc')},'hardware_accessed':False,'physical_complete':False,'runtime_admitted':False,'limits':['Source image/lease/context/security labels remain caller declarations','Non-secure visibility unknown: raw preserved with zero known_mask except common TYPER','Unavailable NS ABPR is null; original raw retained only in conversion receipt','Alias labels describe synthetic layout, not a second view measurement']}
 return manifest,result,receipt

def main():
 p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--expected-image-sha256',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 info=a.input.stat();v.require(stat.S_ISREG(info.st_mode) and info.st_size<=2*1024*1024,'regular bounded input required')
 with a.input.open('rb') as handle:raw=handle.read(2*1024*1024+1)
 v.require(len(raw)<=2*1024*1024,'input grew beyond limit')
 manifest,result,receipt=convert(json.loads(raw,object_pairs_hook=v.unique),a.expected_image_sha256)
 receipt['source_file_sha256']=hashlib.sha256(raw).hexdigest()
 a.output.mkdir(parents=True,exist_ok=False)
 for name,data in (('manifest.json',manifest),('validation.json',result),('conversion.json',receipt)):
  (a.output/name).write_text(json.dumps(data,indent=2)+'\n')
 print(receipt['status'])
if __name__=='__main__':main()
