#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Run exact copied-main objects linked ONLY to A53 RAM-only service sentinels."""
import argparse,hashlib,json,os,re,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--artifacts',type=Path,required=True);p.add_argument('--copy-artifacts',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.artifacts
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
subprocess.run([sys.executable,str(Path(__file__).with_name('inspect-gic-foreground-copy.py')),'--artifacts',str(a.copy_artifacts),'--output',str(root/'copy-gate.json')],check=True,capture_output=True,text=True)
for name in ('default-off.o','enabled-unbound.o'):assert sha(root/name)==sha(a.copy_artifacts/name),'main object changed'
for name in ('gic_observer_mock.h','gic_observer_cursor_mock.h','gic_foreground_ram_harness.c'):assert (root/name).read_bytes()==(Path(__file__).parent/name).read_bytes(),'RAM source changed'
allowed={'print_ip','print_ip_settings','main','callback_entry','check','context','dhcp_start','genesys_debug_start','genesys_kernel_poll','genesys_kernel_start','genesys_management_start','gic_foreground_test_entry','goc_copy_only_foreground_noop','goc_step','init_platform','lwip_init','memset','netif_set_default','netif_set_up','print','print_app_header','read_word','snprintf','start_application','tcp_fasttmr','tcp_slowtmr','transfer_data','xemac_add','xemacif_input','xil_printf'}
frames={};digests={}
for mode in ('enabled','default-off','missing-hook'):
 assert not (root/(mode+'.undefined')).read_text().strip()
 elf=root/(mode+'.elf');digests[mode]=sha(elf)
 table=subprocess.check_output(['readelf','-sW',str(elf)],text=True)
 functions={f[-1].split('.')[0] for line in table.splitlines() if len(f:=line.split())>=8 and f[3]=='FUNC'}
 assert functions<=allowed,functions-allowed
 assert {'main','goc_copy_only_foreground_noop','gic_foreground_test_entry'}<=functions
 text=(root/(mode+'.dis')).read_text();instructions='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',text,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',instructions,re.M)
 assert not re.search(r'\b[qdsv][0-9]+\b',instructions)
 frame={}
 for line in (root/(mode+'-harness.su')).read_text().splitlines():
  name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1].split('.')[0]]=int(size)
 if mode=='enabled':
  for name,size in {'goc_step':144,'callback_entry':32,'read_word':48,'context':32,'goc_copy_only_foreground_noop':64,'memset':16}.items():assert frame[name]==size,(name,frame[name])
 frames[mode]=frame
q=Path('/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/bin/qemu-aarch64');env=dict(os.environ,LD_LIBRARY_PATH='/srv/codex-hil-data/artiq-zynqmp/toolchains/abi-verified/root/usr/lib/x86_64-linux-gnu')
runs=[]
for mode,cases in (('enabled',range(8)),('default-off',(0,7)),('missing-hook',(0,))):
 for case in cases:
  elf=root/(mode+'.elf');assert sha(elf)==digests[mode]
  cp=subprocess.run([str(q),'-cpu','cortex-a53',str(elf),str(case)],capture_output=True,text=True,env=env,timeout=10)
  (root/(mode+'-'+str(case)+'.log')).write_text(cp.stdout+cp.stderr)
  assert not cp.stderr,(mode,case,cp.stderr)
  if mode=='missing-hook':assert cp.returncode==99 and 'PASS' not in cp.stdout
  else:assert cp.returncode==0 and cp.stdout=='GIC_FOREGROUND_RAM_PASS\n',(mode,case,cp.returncode,cp.stdout)
  runs.append({'mode':mode,'case':case,'turns':1200 if mode!='missing-hook' else None,'exit_code':cp.returncode})
r={'status':'EXACT_COPY_MAIN_A53_RAM_FOREGROUND_10_CASES_AND_MISSING_HOOK_NEGATIVE_PASS','runs':runs,'frames_bytes':frames,'preexecution_elf_sha256':digests,'main_object_sha256':{name:sha(root/name) for name in ('default-off.o','enabled-unbound.o')},'hardware_accessed':False,'runtime_admitted':False,'limits':['Original copied main object; all BSP/lwIP/management/worker symbols are RAM-only sentinels, not real services','1200 turns per case proves test call order/count budget, not physical latency or hardware recovery','Failure at context/first/middle/final read, busy pause/permanent busy and post-ready withdrawal are mock-only','Only separate Linux-user test ELF linked, no retained firmware image/backend/deployment','Own frames include cursor144/read48/context32/callback_entry32/hook64; main80 from copy gate; no production aggregate bound']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
