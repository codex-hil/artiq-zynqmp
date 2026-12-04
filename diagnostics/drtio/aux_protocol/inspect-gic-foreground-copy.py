#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Require default-off code identity for a copy-only, unbound foreground hook."""
import argparse,hashlib,importlib.util,json,re,struct,tempfile
from pathlib import Path

def module(name,file):
 s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(file));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
reader=module('sections','inspect-retained-caller.py')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def bss_size(path):
 raw=path.read_bytes();off=struct.unpack_from('<Q',raw,40)[0];size,n,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,off+i*size) for i in range(n)]
 names=raw[rows[names][4]:rows[names][4]+rows[names][5]]
 return next(row[5] for row in rows if names[row[0]:].split(b'\0',1)[0]==b'.bss')
def relocs(path):
 raw=path.read_bytes();off=struct.unpack_from('<Q',raw,40)[0];size,n,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,off+i*size) for i in range(n)]
 data=lambda row:raw[row[4]:row[4]+row[5]]
 strings=data(rows[names]);name=lambda i:strings[i:].split(b'\0',1)[0].decode()
 section=next(row for row in rows if name(row[0])=='.rela.text')
 symbols=rows[section[6]];symbol_names=data(rows[symbols[6]])
 result=[]
 for index in range(0,section[5],24):
  pos,info,addend=struct.unpack_from('<QQq',data(section),index)
  sn,flags,other,si,value,length=struct.unpack_from('<IBBHQQ',data(symbols),(info>>32)*24)
  symbol=symbol_names[sn:].split(b'\0',1)[0].decode()
  target_section=name(rows[si][0]) if 0<si<len(rows) else str(si)
  result.append([pos,info&0xffffffff,[symbol,value,addend,target_section]])
 return result
def equal(old,new,left_alias,right_alias):
 a,b=reader.sections(old),reader.sections(new)
 assert a['.text']==b['.text'],'default-off instruction mismatch'
 assert a['.rela.text']==b['.rela.text'],'raw relocation mismatch'
 assert relocs(old)==relocs(new),'default-off relocation target mismatch'
 for key in ('.rodata','.data'):assert a.get(key)==b.get(key),'allocated data mismatch'
 assert bss_size(old)==bss_size(new),'default-off BSS mismatch'

p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.artifacts
prep=json.loads((root/'preparation.json').read_text());old=Path(prep['retained_main']);baseline=root/'retained-main.o';off=root/'default-off.o';enabled=root/'enabled-unbound.o'
assert sha(old)==prep['retained_main_sha256'] and sha(root/'original-main.c')==prep['retained_main_sha256']
assert sha(root/'input/app/src/main.c')==prep['copy_main_sha256']
assert sha(baseline)==prep['retained_object_sha256']
retained_obj=old.parent.parent/'build/CMakeFiles/lwip_echo_server.elf.dir/main.c.obj';assert sha(retained_obj)==sha(baseline)
equal(baseline,off,prep['source_alias_retained'],prep['source_alias_copy'])
frames={}
for mode in ('default-off','enabled-unbound'):
 frame={}
 for line in (root/(mode+'.su')).read_text().splitlines():
  name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
 assert frame=={'print_ip':32,'print_ip_settings':48,'main':80},frame
 frames[mode]=frame
undefined=lambda mode:set(re.findall(r'\bU (\S+)',(root/(mode+'.undefined')).read_text()))
new_symbol='goc_copy_only_foreground_noop'
assert new_symbol not in undefined('default-off')
assert undefined('enabled-unbound')==undefined('default-off')|{new_symbol}
calls=[(row[0],row[2][0]) for row in relocs(enabled) if row[1]==283]
assert [name for _,name in calls[-4:]]==['xemacif_input','transfer_data','genesys_kernel_poll',new_symbol]
assert calls[-1][0]==calls[-2][0]+4,'hook not immediately after worker call'
assert bss_size(enabled)==bss_size(baseline),'enabled object unexpectedly adds state'
# Deliberate instruction corruption must fail equivalence (not just compile).
raw=bytearray(off.read_bytes());text=reader.sections(off)['.text'];start=raw.find(text);assert start>=0
raw[start]^=1
with tempfile.TemporaryDirectory(dir=root) as folder:
 mutant=Path(folder)/'mutant.o';mutant.write_bytes(raw)
 try:equal(baseline,mutant,prep['source_alias_retained'],prep['source_alias_copy'])
 except AssertionError:negative=True
 else:raise AssertionError('instruction corruption accepted')
r={'status':'COPY_ONLY_DEFAULT_OFF_TEXT_RELOCATION_BSS_IDENTITY_PASS','default_off_text_identical':True,'default_off_canonical_relocations_identical':True,'bss_bytes':bss_size(baseline),'enabled_last_calls':calls[-4:],'enabled_new_undefined_symbol':new_symbol,'frames_bytes':frames,'instruction_corruption_refused':negative,'bindings':{p.name:sha(p) for p in (baseline,off,enabled,root/'input/app/src/main.c')},'hardware_accessed':False,'retained_modified':False,'runtime_admitted':False,'limits':['Source-copy object only; no hook definition, cursor/backend storage or runnable image','No source/path normalization: text, readonly data, raw relocations and target meanings match','Enabled call order does not prove scheduler fairness, IRQ safety or physical management latency','Retained/current runtime identity remains unproven; no deployment']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
