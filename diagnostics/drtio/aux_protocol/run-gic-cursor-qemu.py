#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""A53 Linux-user RAM cursor execution and linked own-frame checks only."""
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.artifacts
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
for line in (root/'artifacts.sha256').read_text().splitlines():
 digest,name=line.split();assert sha(root/name)==digest,('changed artifact',name)
 if name.endswith(('.c','.h','.sh')):assert (root/name).read_bytes()==(Path(__file__).parent/name).read_bytes(),('changed source',name)
expected={mode:sha(root/(mode+'.elf')) for mode in ('disabled','enabled','negative')}
frames={};runs=[]
allowed={'main','context','fresh','read_word','tick','goc_step','gic_test_check','memset','memcmp','gic_test_pass'}
for mode in expected:
 assert not (root/(mode+'.undefined')).read_text().strip()
 text=(root/(mode+'.dis')).read_text()
 instructions='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',text,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',instructions,re.M)
 assert not re.search(r'\b[qdsv][0-9]+\b',instructions)
 table=subprocess.check_output(['readelf','-sW',str(root/(mode+'.elf'))],text=True)
 functions={f[-1].split('.')[0] for line in table.splitlines() if len(f:=line.split())>=8 and f[3]=='FUNC'}
 assert functions<=allowed and {'main','memset','memcmp','gic_test_check','gic_test_pass'}<=functions,functions
 frame={}
 for suffix in ('test','support'):
  for line in (root/(mode+'-'+suffix+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static'
   frame[name.rsplit(':',1)[-1].split('.')[0]]=int(size)
 assert frame['memset']==16 and frame['memcmp']==16 and frame['gic_test_check']==0 and frame['gic_test_pass']==16
 if mode=='enabled':
  assert frame=={'fresh':16,'goc_step':144,'context':48,'read_word':96,'tick':64,'main':304,'gic_test_check':0,'memset':16,'memcmp':16,'gic_test_pass':16},frame
  # Frame metadata must agree with linked instructions, including rejected reentry.
  for n in (144,48,96,64):assert f'[sp, #-{n}]!' in text and f'[sp], #{n}' in text
  assert len(re.findall(r'\bblr\s+x[0-9]+',instructions))==3
 elif mode=='disabled':assert frame['main']==80 and not re.search(r'\bblr\b',instructions)
 frames[mode]=frame
q=Path('/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/bin/qemu-aarch64')
env=dict(os.environ,LD_LIBRARY_PATH='/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/lib/x86_64-linux-gnu')
for mode in expected:
 elf=root/(mode+'.elf');assert sha(elf)==expected[mode]
 result=subprocess.run([str(q),'-cpu','cortex-a53',str(elf)],env=env,text=True,capture_output=True,timeout=60)
 (root/(mode+'-execution.log')).write_text(result.stdout+result.stderr)
 assert not result.stderr,(mode,result.stderr)
 if mode=='negative':assert result.returncode==99 and 'PASS' not in result.stdout
 else:assert result.returncode==0 and result.stdout=='GIC_CURSOR_A53_MOCK_PASS\n',(mode,result.returncode,result.stdout)
 runs.append({'mode':mode,'exit_code':result.returncode,'cases':1 if mode in ('disabled','negative') else 43360})
r={'status':'A53_QEMU_CURSOR_43361_CASES_AND_ASSERT_NEGATIVE_PASS','runs':runs,'frames_bytes':frames,'preexecution_elf_sha256':expected,'hardware_accessed':False,'runtime_admitted':False,'limits':['A53 Linux-user ordinary RAM callbacks; no real GIC/IRQ or physical timing','Own step144B frame excludes callbacks/read96/context48/helpers and rejected-recursion step144B','Main304/tick64 frames belong to this harness, not retained firmware; no production aggregate budget','Earlier synchronous frames192/208B and test496B do not transfer','No runtime patch/backend/bank authentication, worker quiescence or management recovery qualification']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
