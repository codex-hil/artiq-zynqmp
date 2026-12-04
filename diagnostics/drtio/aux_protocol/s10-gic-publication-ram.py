# SPDX-License-Identifier: LGPL-3.0-or-later
import itertools,json,pathlib,os,subprocess,hashlib
from gic_publication_model import Slot,step
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);data=bytes((i*17+3)&255 for i in range(328))
states=['EMPTY','WRITING','READY','TAKEN','FAILED','BOGUS',''];ops=['begin','finish','fail','short','take','bad_contract','wrong_owner']
status={'DISABLED':0,'INVALID':1,'REFUSED':2,'BEGUN':3,'CAPTURE_FAILED':4,'PUBLISHED_UNVERIFIED':5,'TAKEN_UNVERIFIED':6}
rows=[]
for initial,name in enumerate(states):
 for seq in itertools.product(range(len(ops)),repeat=3):
  s=Slot(name,data if name in ('READY','TAKEN') else None,1 if name=='WRITING' else None);output=b'old';statuses=[];ss=[];owners=[]
  for index in seq:
   op=ops[index];v=step(s,'finish' if op in ('short','wrong_owner') else 'take' if op=='bad_contract' else op,output,owner=2 if op=='wrong_owner' else 1,payload=data[:-1] if op=='short' else data,contract_ok=op!='bad_contract')
   s,output=v.slot,v.output;statuses.append(status[v.status]);ss.append(states.index(s.state));owners.append(s.owner or 0)
  fmt=lambda values:'{'+','.join(map(str,values))+'}'
  rows.append('{'+str(initial)+','+','.join(fmt(x) for x in [seq,statuses,ss,owners])+'}')
header='struct vector {unsigned initial,op[3],status[3],state[3],owner[3];};\nstatic const struct vector cases[]={\n'+',\n'.join(rows)+'\n};\n'
(out/'publication-vectors.h').write_text(header)
runs=[]
for mode,defs in [('enabled',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1']),('default',[]),('zero',['-DGPR_ENABLE_RAM_ONLY=0']),('constructor-off',['-DGPR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1']),('consumer-off',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1']),('negative',['-DGPR_ENABLE_RAM_ONLY=1','-DGCR_ENABLE_RAM_ONLY=1','-DGRD_ENABLE_RAM_ONLY=1','-DGPR_FORCE_FAILURE'])]:
 binary=out/(mode+'.test');cmd=['gcc','-std=c11','-O2','-Wall','-Wextra','-Werror','-Wno-unused-function','-Wno-unused-variable','-fsanitize=address,undefined','-fno-omit-frame-pointer','-no-pie','-I'+str(out),*defs,'gic_publication_ram.c','gic_capture_record_ram.c','gic_record_diagnostic_ram.c','test_gic_publication_ram.c','-o',str(binary)]
 p=subprocess.run(cmd,capture_output=True,text=True);(out/(mode+'-build.log')).write_text(p.stdout+p.stderr);assert p.returncode==0,p.stderr
 p=subprocess.run([str(binary)],capture_output=True,text=True);(out/(mode+'.stdout')).write_text(p.stdout);(out/(mode+'.stderr')).write_text(p.stderr)
 expected={'enabled':f'GPR_RAM_PASS {len(rows)*3+7}\n','default':'GPR_DISABLED_PASS\n','zero':'GPR_DISABLED_PASS\n','constructor-off':'GPR_CONSTRUCTOR_OFF_PASS\n','consumer-off':'GPR_CONSUMER_OFF_PASS\n'}
 if mode=='negative':assert p.returncode!=0 and not p.stdout and 'Assertion' in p.stderr
 else:assert p.returncode==0 and p.stdout==expected[mode],(mode,p.stdout,p.stderr)
 runs.append({'mode':mode,'exit_code':p.returncode,'stdout':p.stdout,'sha256':hashlib.sha256(binary.read_bytes()).hexdigest(),'command':cmd})
(out/'report.json').write_text(json.dumps({'status':'SERIALIZED_C_PUBLICATION_NATIVE_SANITIZERS_PASS','controls':len(rows)*3+7,'histories':len(rows),'depth':3,'runs':runs,'header_sha256':hashlib.sha256(header.encode()).hexdigest(),'hardware_access':False,'concurrency_proved':False,'production_hook_defined':False},indent=2)+'\n')
