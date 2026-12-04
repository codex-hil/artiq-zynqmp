#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Compile-only A53 object/ABI/frame audit; excludes callback/helper/IRQ stacks."""
import argparse,hashlib,json,re,struct
from pathlib import Path

def require(ok,message):
 if not ok:raise ValueError(message)

def sections(raw):
 require(raw[:6]==b'\x7fELF\x02\x01','ELF64 little endian required')
 require(struct.unpack_from('<H',raw,18)[0]==183,'AArch64 required')
 offset=struct.unpack_from('<Q',raw,40)[0]
 size,count,names=struct.unpack_from('<HHH',raw,58)
 rows=[struct.unpack_from('<IIQQQQIIQQ',raw,offset+i*size) for i in range(count)]
 strings=raw[rows[names][4]:rows[names][4]+rows[names][5]]
 return {strings[row[0]:].split(b'\0',1)[0].decode():row for row in rows}

def inspect(root,source):
 for line in (root/'artifacts.sha256').read_text().splitlines():
  digest,name=line.split();require(hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,'artifact hash mismatch: '+name)
  if name.endswith(('.c','.h','.sh')):require((root/name).read_bytes()==(source/name).read_bytes(),'local/remote source mismatch: '+name)
 frames={};objects={}
 for mode in ('disabled','enabled'):
  raw=(root/(mode+'.o')).read_bytes();sec=sections(raw)
  require(sec['.bss'][5]==10448 and sec['.bss'][8]==64,'static buffers size/alignment mismatch')
  nm=(root/(mode+'.nm')).read_text();require(re.findall(r'^\s+U (\S+)$',nm,re.M)==['memset'],'unexpected external helper')
  address=int(re.search(r'^([0-9a-f]+)\s+[0-9a-f]+ R gmo_a53_layout$',nm,re.M)[1],16)
  layout=struct.unpack_from('<8I',raw,sec['.rodata'][4]+address)
  require(layout==(24,2608,5224,10448,8,8,28,645),'layout mismatch')
  frame={}
  for line in (root/(mode+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');require(kind=='static','unbounded frame')
   frame[name.rsplit(':',1)[-1]]=int(size)
  expected={'gmo_a53_probe':32,'gmo_a53_second_probe':16} if mode=='disabled' else {'gmo_observe.part.0':192,'gmo_a53_probe':0,'gmo_a53_second_probe':0}
  require(frame==expected,'unexpected stack metadata')
  dis=(root/(mode+'.dis')).read_text()
  instructions='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
  require(not re.search(r'^(?:mrs|msr|eret|svc|hvc|smc|dc|ic|tlbi)\b',instructions,re.M),'system instruction found')
  require(not re.search(r'\b[qdsv][0-9]+\b',instructions),'SIMD/FPU operand found')
  require(len(re.findall(r'\bblr\s+x[0-9]+',dis))==(0 if mode=='disabled' else 3),'callback callsite mismatch')
  if mode=='enabled':
   require('[sp, #-192]!' in dis and '[sp], #192' in dis,'observer frame code mismatch')
   require('.bss+0x1468' in dis,'second static buffer offset missing')
  frames[mode]=frame;objects[mode]=hashlib.sha256(raw).hexdigest()
 return {'status':'A53_MOCK_OBJECT_ABI_FRAME_AUDIT_PASS','frames_bytes':frames,'object_sha256':objects,'result_bytes':5224,'static_pair_bytes':10448,'bss_base_alignment':64,'result_stride':5224,'external_helpers':['memset'],'enabled_indirect_callback_sites':3,'hardware_accessed':False,'runtime_admitted':False,'limits':['Compile-only object; no A53 execution or runtime linkage','192B is observer own frame only, excluding external memset and callbacks, caller, IRQ/FPU nesting','64B base alignment applies to array; second element is only naturally aligned','No hardware binding/security view authentication, callback watchdog or production stack qualification']}

def main():
 p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 r=inspect(a.artifacts,Path(__file__).parent)
 # Make sure weakened stack metadata is rejected rather than lowering budget.
 import tempfile,shutil
 with tempfile.TemporaryDirectory(dir=a.artifacts) as folder:
  mutant=Path(folder)
  for item in a.artifacts.iterdir():
   if item.is_file():shutil.copyfile(item,mutant/item.name)
  f=mutant/'enabled.su';f.write_text(f.read_text().replace('\t192\t','\t96\t'))
  try:inspect(mutant,Path(__file__).parent)
  except ValueError:r['negative_control']='weakened stack metadata refused'
  else:raise AssertionError('weakened metadata accepted')
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
if __name__=='__main__':main()
