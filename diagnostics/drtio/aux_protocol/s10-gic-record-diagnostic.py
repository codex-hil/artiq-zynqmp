# SPDX-License-Identifier: LGPL-3.0-or-later
import os,pathlib,subprocess,json,hashlib
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);out.mkdir(exist_ok=True)
runs=[]
def run(cmd):
 p=subprocess.run(cmd,capture_output=True,text=True);return p
for mode,defs in [('enabled',['-DGRD_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGRD_ENABLE_RAM_ONLY=0']),('assert',['-DGRD_ENABLE_RAM_ONLY=1','-DGRD_TEST_FORCE_FAILURE=1'])]:
 binary=out/(mode+'.test')
 cmd=['gcc','-std=c11','-O2','-Wall','-Wextra','-Werror','-Wno-unused-function','-Wno-unused-variable','-fsanitize=address,undefined','-fno-omit-frame-pointer','-no-pie','-DGCR_ENABLE_RAM_ONLY=1',*defs,'gic_record_diagnostic_ram.c','gic_capture_record_ram.c','test_gic_record_diagnostic_ram.c','-o',str(binary)]
 p=run(cmd);(out/(mode+'-build.log')).write_text(p.stdout+p.stderr);assert p.returncode==0,p.stderr
 p=run([str(binary)]);(out/(mode+'.stdout')).write_text(p.stdout);(out/(mode+'.stderr')).write_text(p.stderr)
 if mode=='enabled':assert p.returncode==0 and p.stdout.startswith('GRD_DIAGNOSTIC_PASS '),(p.returncode,p.stdout,p.stderr)
 elif mode=='assert':assert p.returncode!=0 and not p.stdout and 'Assertion' in p.stderr
 else:assert p.returncode==0 and p.stdout=='GRD_DISABLED_PASS\n'
 runs.append({'mode':mode,'exit_code':p.returncode,'stdout':p.stdout,'sha256':hashlib.sha256(binary.read_bytes()).hexdigest(),'command':cmd})
(out/'report.json').write_text(json.dumps({'status':'NATIVE_DIAGNOSTIC_ONLY_SANITIZERS_PASS','runs':runs,'hardware_access':False,'recovery_admitted':False,'a53_tested':False},indent=2)+'\n')
