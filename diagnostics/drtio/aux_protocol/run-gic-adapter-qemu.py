#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""A53 Linux-user adapter tests; no board access, firmware hook or backend."""
import argparse,hashlib,importlib.util,json,os,re,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.artifacts
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
for line in (root/'artifacts.sha256').read_text().splitlines():
 digest,name=line.split();assert sha(root/name)==digest,('changed artifact',name)
 if name.endswith(('.c','.h','.sh')):assert (root/name).read_bytes()==(Path(__file__).parent/name).read_bytes(),('changed source',name)
s=importlib.util.spec_from_file_location('elf',Path(__file__).with_name('inspect-gic-observer-a53.py'));elf=importlib.util.module_from_spec(s);s.loader.exec_module(elf)
def section_bytes(path,name):
 raw=path.read_bytes();row=elf.sections(raw)[name];return raw[row[4]:row[4]+row[5]]
off=root/'disabled-gic_foreground_ram_adapter.o';zero=root/'explicit-zero-gic_foreground_ram_adapter.o'
assert section_bytes(off,'.text')==section_bytes(zero,'.text'),'macro0 changes disabled code'
frames={};digests={}
allowed={'goa_arm','goa_poll','goa_peek','main','doomed','entry','context','read_word','gic_test_check','memset','gic_test_pass'}
for mode in ('disabled','enabled','explicit-zero','negative'):
 assert not (root/(mode+'.undefined')).read_text().strip()
 image=root/(mode+'.elf');digests[mode]=sha(image)
 table=subprocess.check_output(['readelf','-sW',str(image)],text=True)
 functions={f[-1].split('.')[0] for line in table.splitlines() if len(f:=line.split())>=8 and f[3]=='FUNC'}
 assert functions<=allowed,functions-allowed
 text=(root/(mode+'.dis')).read_text();instructions='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',text,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',instructions,re.M)
 assert not re.search(r'\b[qdsv][0-9]+\b',instructions)
 obj=root/(mode+'-gic_foreground_ram_adapter.o');sections=elf.sections(obj.read_bytes());nm=(root/(mode+'-adapter.nm')).read_text()
 if mode in ('disabled','explicit-zero'):
  assert sections['.bss'][5]==0 and not re.search(r'\bU\b',nm) and not re.search(r'\b[bB]\b',nm)
  assert not re.search(r'\bblr\b',instructions)
 else:assert sections['.bss'][5]==5272 and sections['.bss'][8]==64 and re.search(r'\bb\s+owner$',nm,re.M)
 frame={}
 for unit in ('gic_foreground_ram_adapter','test_gic_foreground_ram_adapter','gic_adapter_a53_support'):
  for line in (root/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1].split('.')[0]]=int(size)
 if mode=='enabled':
  assert frame=={'goa_arm':0,'goa_poll':160,'goa_peek':0,'doomed':16,'entry':64,'read_word':64,'context':48,'main':96,'gic_test_check':0,'memset':16,'gic_test_pass':16},frame
  assert '[sp, #-160]!' in text and '[sp], #160' in text
  assert len(re.findall(r'\bblr\s+x[0-9]+',instructions))==3
 frames[mode]=frame
q=Path('/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/bin/qemu-aarch64');env=dict(os.environ,LD_LIBRARY_PATH='/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/lib/x86_64-linux-gnu')
runs=[]
for mode in digests:
 for case in range(1 if mode=='negative' else 10):
  image=root/(mode+'.elf');assert sha(image)==digests[mode]
  cp=subprocess.run([str(q),'-cpu','cortex-a53',str(image),str(case)],capture_output=True,text=True,env=env,timeout=10)
  (root/(mode+'-'+str(case)+'.log')).write_text(cp.stdout+cp.stderr)
  assert not cp.stderr,(mode,case,cp.stderr)
  if mode=='negative':assert cp.returncode==99 and 'PASS' not in cp.stdout
  else:assert cp.returncode==0 and cp.stdout=='GIC_RAM_ADAPTER_A53_PASS\n',(mode,case,cp.returncode,cp.stdout)
  runs.append({'mode':mode,'case':case,'exit_code':cp.returncode})
r={'status':'A53_PRIVATE_ADAPTER_30_CASES_AND_ASSERT_NEGATIVE_PASS','runs':runs,'frames_bytes':frames,'preexecution_elf_sha256':digests,'disabled_macro0_text_identical':True,'enabled_private_bss_bytes':5272,'enabled_bss_alignment':64,'hardware_accessed':False,'runtime_admitted':False,'limits':['A53 Linux-user RAM-only callbacks; no real services/IRQ/MMIO execution','Poll160B includes inline cursor, arm/peek0B; test callbacks/main/helper and recursive rejection excluded from own-frame figure','Default-disabled and explicit0 adapters have no BSS/undefined/callback calls; test harness storage remains separate','Only mock ABI/state behavior, not physical timing/current image/bank or recovery qualification','No runtime hook binding/retained source edit/deployment or production aggregate stack budget']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
