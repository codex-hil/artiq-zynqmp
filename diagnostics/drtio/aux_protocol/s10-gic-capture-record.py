#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Native owned-record lifetime/bounds controls only, no hardware capture."""
import json,os,pathlib,re,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
def run(cmd):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==0,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
common=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror','-fno-builtin','-fno-tree-loop-distribute-patterns']
logs={};helpers={}
for mode,defs in [('enabled',['-DGCR_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGCR_ENABLE_RAM_ONLY=0'])]:
 image=out/mode;run(common+['-fsanitize=address,undefined','-fno-omit-frame-pointer',*defs,'gic_capture_record_ram.c','test_gic_capture_record_ram.c','-o',str(image)])
 log=run([str(image)]);assert log.startswith('PASS ');(out/(mode+'.log')).write_text(log);logs[mode]=log
 obj=out/(mode+'.o');run(common+defs+['-c','gic_capture_record_ram.c','-o',str(obj)])
 nm=run(['nm','-S',str(obj)]);(out/(mode+'.nm')).write_text(nm)
 undefined=run(['nm','-u',str(obj)]).split();names=sorted(undefined[i+1] for i in range(0,len(undefined),2));assert set(names)<={'__stack_chk_fail'}
 if mode!='enabled':assert not names
 dis=run(['objdump','-dr',str(obj)]);(out/(mode+'.dis')).write_text(dis)
 if names:assert '%fs:0x28' in dis and '__stack_chk_fail' in dis
 assert not any(f[-2] in ('b','B','d','D') for line in nm.splitlines() if len(f:=line.split())>=3)
 run(['objcopy','-O','binary','--only-section=.text',str(obj),str(out/(mode+'.text'))]);helpers[mode]=names
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
controls=int(re.search(r'^PASS (\d+)',logs['enabled'])[1])
report={'status':'NATIVE_OWNED_CAPTURE_RECORD_RAM_PASS','controls':controls,'logs':logs,'native_runtime_helpers':helpers,'disabled_zero_text_identical':True,'record_bytes':328,'raw_context_bytes':56,'frame_bytes':176,'raw_alignment_cases_per_source':16,'source_declarations':['synthetic','unverified'],'guard_page_lifetime_test':True,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'recovery_performed':False,'handler_installed':False,'production_hook_defined':False,'limits':['Native RAM copy only; no actual stack/banked capture or A53 constructor ABI/stack qualification','No borrowed pointer/address retained and no automatic image/security/request/CPU/FAR-validity inference','Fixed byte bounds do not establish atomicity, poll budget or bus/handler timing']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','controls','logs','native_runtime_helpers')},indent=2))
