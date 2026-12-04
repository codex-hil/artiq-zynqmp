#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""File-only provenance manifest. Never authenticates or admits physical state."""
import argparse,importlib.util,json,re,stat
from pathlib import Path
s=importlib.util.spec_from_file_location('v1',Path(__file__).with_name('validate-gic-snapshot.py'))
v=importlib.util.module_from_spec(s);s.loader.exec_module(v)

def fields(obj,names,label):
 v.require(type(obj) is dict and set(obj)==set(names.split()),label+': unknown/missing fields')
def text(value,label):
 v.require(type(value) is str and bool(value.strip()),label+': nonempty text required')

def bank(data):
 fields(data,'view context transport records','bank')
 view=data['view'];v.require(view in ('secure','nonsecure'),'invalid view')
 ctx=data['context'];fields(ctx,'cpu current_el daif provenance reference','context')
 v.require(type(ctx['cpu']) is int and ctx['cpu']==0,'CPU0 required')
 v.require(ctx['provenance'] in ('declared','unknown'),'invalid context provenance')
 text(ctx['reference'],'context reference')
 if ctx['provenance']=='unknown':v.require(ctx['current_el'] is None and ctx['daif'] is None,'unknown context must not fabricate EL/DAIF')
 else:
  v.require(type(ctx['current_el']) is int and ctx['current_el'] in (1,2,3),'invalid EL');v.uint(ctx['daif'],64,'DAIF')
 t=data['transport'];fields(t,'method cpu_bank security_view reference','transport')
 v.require(t['method'] in ('mock','unbound'),'no live transport binding supported')
 v.require(t['cpu_bank'] in ('cpu0','unknown'),'invalid CPU bank')
 v.require(t['security_view'] in (view,'unknown'),'mislabeled security view');text(t['reference'],'transport reference')
 records=data['records'];v.require(type(records) is list and 1<=len(records)<=645,'invalid record count')
 mapped={};counts={key:0 for key in ('measured','unavailable','filtered','aliased')}
 for item in records:
  fields(item,'address state raw known_mask alias_of reason','record')
  addr=v.uint(item['address'],64,'address');v.require(addr not in mapped and addr not in v.FORBIDDEN,'duplicate/forbidden address')
  state=item['state'];v.require(state in counts,'invalid state');counts[state]+=1
  text(item['reason'],'record reason');mask=v.uint(item['known_mask'],32,'known mask')
  if state=='unavailable':v.require(item['raw'] is None and mask==0 and item['alias_of'] is None,'unavailable value must remain absent')
  else:
   v.uint(item['raw'],32,'raw word')
   v.require(ctx['provenance']=='declared' and t['cpu_bank']=='cpu0' and t['security_view']==view,'unknown context/transport cannot carry measured data')
   v.require(mask==0xffffffff if state in ('measured','aliased') else mask!=0xffffffff,'state/mask mismatch')
   if state=='aliased':
    v.require(view=='secure' and addr==v.CPU+0x1c and item['alias_of']=={'view':'nonsecure','address':v.CPU+8},'unsupported alias claim')
   else:v.require(item['alias_of'] is None,'direct/filtered value cannot claim alias')
  if addr==v.CPU+0x1c:
   v.require(state=='unavailable' if view=='nonsecure' else state in ('aliased','unavailable'),'ABPR requires explicit alias/unavailability')
  mapped[addr]=item
 v.require(v.DIST+4 in mapped,'TYPER record required')
 typer=mapped[v.DIST+4]
 if typer['state']=='unavailable':
  v.require(set(mapped)=={v.DIST+4},'unknown geometry permits only unavailable TYPER')
  geometry=None
 else:
  v.require(typer['state']=='measured','TYPER must be direct or unavailable')
  geometry=v.irq_count(typer['raw']);v.require(set(mapped)==v.addresses(geometry),'geometry coverage mismatch')
 return {'view':view,'geometry_slots':geometry,'states':counts,'declared_context':ctx['provenance']=='declared','unverified':True}

def validate(data):
 fields(data,'schema kind capture_id board_serial cpu image_sha256 canonical_lease before after','manifest')
 v.require(data['schema']=='gic-provenance-v2','unsupported schema')
 v.require(data['kind'] in ('synthetic','unverified-file'),'unsupported kind')
 text(data['capture_id'],'capture id')
 v.require(data['board_serial']=='210383B7F02DA','wrong board')
 v.require(type(data['cpu']) is int and data['cpu']==0,'wrong CPU')
 v.require(type(data['image_sha256']) is str and re.fullmatch('[0-9a-f]{64}',data['image_sha256']) is not None,'invalid image digest')
 v.require(data['canonical_lease']=='/home/codex-hil/.cache/genesys-210383B7F02DA.lock','lease metadata required')
 summaries={}
 for phase in ('before','after'):
  banks=data[phase];v.require(type(banks) is list and len(banks)==2,'two view declarations required')
  summaries[phase]=[bank(b) for b in banks]
  v.require([b['view'] for b in banks]==['secure','nonsecure'],'fixed distinct view order required')
  geometries={b['geometry_slots'] for b in summaries[phase] if b['geometry_slots'] is not None}
  v.require(len(geometries)<=1,'cross-view geometry mismatch')
 stable=data['before']==data['after']
 return {'status':'VALID_UNVERIFIED_MANIFEST','kind':data['kind'],'bookends_equal':stable,'summaries':summaries,'hardware_admitted':False,'runtime_admitted':False,'physical_complete':False,'limitations':['File validation cannot authenticate caller-supplied image/context/lease/transport claims','Filtered, aliased or unavailable data is not direct observation of another bank','Matching bookends do not exclude ABA; unequal bookends remain unstable evidence','No live backend, current image proof, IRQ nesting or recovery admission']}

def main():
 p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 code=0
 try:
  info=a.input.stat();v.require(stat.S_ISREG(info.st_mode) and info.st_size<=2*1024*1024,'regular manifest within size limit required')
  with a.input.open('rb') as handle:raw=handle.read(2*1024*1024+1)
  v.require(len(raw)<=2*1024*1024,'manifest grew beyond limit')
  result=validate(json.loads(raw,object_pairs_hook=v.unique))
 except (ValueError,TypeError,KeyError,OSError) as error:
  code=2;result={'status':'REJECTED_MANIFEST','reason':str(error),'physical_complete':False,'hardware_admitted':False,'runtime_admitted':False}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n');print(result['status']);raise SystemExit(code)
if __name__=='__main__':main()
