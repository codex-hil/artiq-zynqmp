#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Research software qualification job: exact main + single-view RAM cursor, no hardware."""
import hashlib,json,os,pathlib,re,subprocess,tarfile
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);work=out/'work';work.mkdir()
manifest=json.loads((src/'bundle-manifest.json').read_text())
with tarfile.open(src/'inputs.tar.gz') as archive:
 members=archive.getmembers();assert {m.name for m in members}==set(manifest)
 for member in members:
  assert member.isfile() and not pathlib.PurePosixPath(member.name).is_absolute() and '..' not in pathlib.PurePosixPath(member.name).parts
  target=work/member.name;target.parent.mkdir(parents=True,exist_ok=True)
  raw=archive.extractfile(member).read();assert hashlib.sha256(raw).hexdigest()==manifest[member.name];target.write_bytes(raw)
prefix=pathlib.Path.home()/'graviq-worker/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf'
gcc=str(prefix)+'-gcc';subprocess.run([gcc,'--version'],check=True)
common=['-std=c11','-O2','-Wall','-Wextra','-Werror','-DSDT','-mcpu=cortex-a53','-mgeneral-regs-only','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fstack-usage','-I'+str(work/'input/bsp/include')]
runs=[];commands=[];frames={};storage={}
for name,digest in json.loads((src/'main-object-bindings.json').read_text()).items():
 assert hashlib.sha256((work/name).read_bytes()).hexdigest()==digest
allowed={'print_ip','print_ip_settings','main','callback_entry','check','context','dhcp_start','genesys_debug_start','genesys_kernel_poll','genesys_kernel_start','genesys_management_start','gic_foreground_test_entry','goc_copy_only_foreground_noop','gsv_arm','gsv_step','gsv_peek','gsv_address','gsv_fail','gsv_context_equal','init_platform','lwip_init','memset','netif_set_default','netif_set_up','print','print_app_header','read_word','snprintf','start_application','tcp_fasttmr','tcp_slowtmr','transfer_data','xemac_add','xemacif_input','xil_printf'}
for mode,defs,main,cases in (
 ('enabled',['-DGSV_ENABLE_RAM_ONLY=1'],'enabled-unbound.o',range(8)),
 ('default-off',['-DEXPECT_COPY_HOOK=0'],'default-off.o',(0,7)),
 ('adapter-off',['-DEXPECT_ADAPTER_ENABLED=0'],'enabled-unbound.o',(0,7)),
 ('missing-hook',['-DGSV_ENABLE_RAM_ONLY=1'],'default-off.o',(0,))):
 objects=[]
 for unit in ('gic_single_view_ram','gic_single_view_composition_harness'):
  obj=mode+'-'+unit+'.o';cmd=[gcc,*common,*defs,'-c',unit+'.c','-o',obj];commands.append(cmd);subprocess.run(cmd,cwd=work,check=True);objects.append(obj)
 image=mode+'.elf';cmd=[gcc,'-nostdlib','-static','-Wl,-e,_start','-Wl,--build-id=none',main,*objects,'-o',image];commands.append(cmd);subprocess.run(cmd,cwd=work,check=True)
 undefined=subprocess.check_output([str(prefix)+'-nm','-u',image],cwd=work,text=True);assert not undefined.strip()
 dis=subprocess.check_output([str(prefix)+'-objdump','-d',image],cwd=work,text=True);(work/(mode+'.dis')).write_text(dis)
 ins='\n'.join(re.findall(r'^\s*[0-9a-f]+:\s+[0-9a-f]{8}\s+(.+)$',dis,re.M))
 assert not re.search(r'^(?:mrs|msr|eret|hvc|smc|dc|ic|tlbi)\b',ins,re.M)
 assert not re.search(r'\b[qdsv][0-9]+\b',ins)
 symbols=subprocess.check_output([str(prefix)+'-readelf','-sW',image],cwd=work,text=True)
 functions={f[-1].split('.')[0] for line in symbols.splitlines() if len(f:=line.split())>=8 and f[3]=='FUNC'};assert functions<=allowed,functions-allowed
 nm=subprocess.check_output([str(prefix)+'-nm','-S',objects[0]],cwd=work,text=True);(work/(mode+'-adapter.nm')).write_text(nm)
 if mode in ('default-off','adapter-off'):assert not re.search(r'\b[bBU]\b',nm)
 frame={}
 for unit in ('gic_single_view_ram','gic_single_view_composition_harness'):
  for line in (work/(mode+'-'+unit+'.su')).read_text().splitlines():
   name,size,kind=line.split('\t');assert kind=='static';frame[name.rsplit(':',1)[-1]]=int(size)
 frames[mode]=frame
 # Include compiler-generated parts/clones, not only an entry wrapper.
 own=lambda prefix:max(v for k,v in frame.items() if k==prefix or k.startswith(prefix+'.'))
 assert own('gsv_step')<=256 and own('gsv_arm')<=64 and own('gsv_peek')<=64
 if mode in ('enabled','missing-hook'):
  owner=next(line.split() for line in nm.splitlines() if line.endswith(' gsv_owner'));assert int(owner[1],16)==5360
  sections=subprocess.check_output([str(prefix)+'-readelf','-SW',objects[0]],cwd=work,text=True)
  bss=next(line for line in sections.splitlines() if '] .bss ' in line);assert int(bss.split()[-1])==64
  storage[mode]={'private_owner_bytes':5360,'alignment':64}
 else:storage[mode]={'private_owner_bytes':0}
 digest=hashlib.sha256((work/image).read_bytes()).hexdigest()
 for case in cases:
  assert hashlib.sha256((work/image).read_bytes()).hexdigest()==digest
  cp=subprocess.run(['/usr/bin/qemu-aarch64','-cpu','cortex-a53',str(work/image),str(case)],capture_output=True,text=True,timeout=10)
  (work/(mode+'-'+str(case)+'.log')).write_text(cp.stdout+cp.stderr)
  assert not cp.stderr,(mode,case,cp.stderr)
  if mode=='missing-hook':assert cp.returncode==99 and 'PASS' not in cp.stdout
  else:assert cp.returncode==0 and cp.stdout=='GIC_SINGLE_VIEW_COMPOSITION_PASS\n',(mode,case,cp.returncode,cp.stdout)
  runs.append({'mode':mode,'case':case,'turns':6000 if mode!='missing-hook' else None,'exit_code':cp.returncode,'elf_sha256':digest})
(out/'commands.json').write_text(json.dumps(commands,indent=2)+'\n')
(out/'qualification.json').write_text(json.dumps({'status':'S10_EXACT_MAIN_SINGLE_VIEW_RAM_12_CASES_AND_NEGATIVE_PASS','project_task':'GRAVIQ-ARTIQ-GENESYS-SINGLE-VIEW-COMPOSITION-001','runs':runs,'frames_bytes':frames,'storage':storage,'bundle_inputs':manifest,'hardware_accessed':False,'runtime_admitted':False,'limits':['A53 Linux-user RAM-only service sentinels, not physical network/IRQ/recovery','No retained source edit; exact copied main objects supplied by checksum','No live GIC backend or deployable firmware']},indent=2)+'\n');print(json.dumps({'status':'S10_SINGLE_VIEW_COMPOSITION_PASS','frames_bytes':frames,'storage':storage},indent=2))
