#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Native RAM decoder bounds/preservation qualification, no HW/frame capture."""
import json,os,pathlib,re,subprocess
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);commands=[]
fixture=json.loads(pathlib.Path('vector-frame-fixture.json').read_text())
header=out/'frame_fixture.h'
header.write_text('#if defined(GFV_ENABLE_RAM_ONLY) && GFV_ENABLE_RAM_ONLY\nstatic const unsigned char fixture_hash[32]={'+','.join(str(x) for x in bytes.fromhex(fixture['retained_elf_sha256']))+'};\nstatic const int fixture_offsets[31]={'+','.join(str(fixture['slot_offsets_from_saved_sp'].get('x'+str(i),-1)) for i in range(31))+'};\n#endif\n')
def run(cmd):
 commands.append(cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
 assert cp.returncode==0,(cmd,cp.returncode,cp.stdout,cp.stderr)
 return cp.stdout+cp.stderr
common=['gcc','-std=c11','-O1','-Wall','-Wextra','-Werror','-fno-builtin']
logs={};bss={}
for mode,defs in [('enabled',['-DGFV_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGFV_ENABLE_RAM_ONLY=0'])]:
 image=out/mode
 run(common+['-fsanitize=address,undefined','-fno-omit-frame-pointer','-I'+str(out),*defs,'gic_frame_view_ram.c','test_gic_frame_view_ram.c','-o',str(image)])
 log=run([str(image)]);assert log.startswith('PASS ');(out/(mode+'.log')).write_text(log);logs[mode]=log
 obj=out/(mode+'.o');run(common+defs+['-c','gic_frame_view_ram.c','-o',str(obj)])
 assert not run(['nm','-u',str(obj)]).strip()
 symbols=run(['nm','-S',str(obj)]);(out/(mode+'.nm')).write_text(symbols)
 assert not any(f[-2] in ('b','B','d','D') for line in symbols.splitlines() if len(f:=line.split())>=3)
 run(['objcopy','-O','binary','--only-section=.text',str(obj),str(out/(mode+'.text'))])
assert (out/'default.text').read_bytes()==(out/'zero.text').read_bytes()
count=int(re.search(r'^PASS (\d+)',logs['enabled'])[1])
report={'status':'NATIVE_RAM_FRAME_DECODER_PASS','controls':count,'logs':logs,'disabled_zero_text_identical':True,'module_has_no_bss_or_undefined_symbols':True,'commands':commands,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'handler_installed':False,'limits':['Native synthetic RAM bytes only; no A53 code/stack/capture/exception execution','Decoder supplies slots/known flags only, no continuation classifier or frame/banked write','Failure leaves output unchanged; callers must check current return status, not cached data']}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k] for k in ('status','controls','logs')},indent=2))
