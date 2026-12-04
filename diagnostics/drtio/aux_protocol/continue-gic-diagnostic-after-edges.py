# SPDX-License-Identifier: LGPL-3.0-or-later
"""Bounded one-shot dependency gate; shared queue timer owns dispatch/collection."""
import pathlib,json,hashlib,subprocess,time
home=pathlib.Path.home();root=home/'.local/state/graviq-plock/jobs'
task=home/'graviq-plock/tasks/gic-record-diagnostic-a53-20261204-v1'
edge=root/'20261204T195858Z-de963e8c';spec=json.loads((task/'task.json').read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def existing():
 return [p.parent.name for p in root.glob('*/job.json') if json.loads(p.read_text()).get('project_task')==spec['project_task']]
for attempt in range(240):
 found=existing()
 if found:
  assert len(found)==1,found
  print('EXISTING_A53_JOB',found[0],flush=True);break
 state=json.loads((edge/'state.json').read_text())['state']
 if state in ('failed','interrupted'):raise RuntimeError('Edge queue state '+state)
 if state=='completed':
  a=edge/'artifacts';result=json.loads((a/'result.json').read_text());report=json.loads((a/'report.json').read_text());job=json.loads((edge/'job.json').read_text())
  assert result['exit_code']==0 and result['inputs']==job['inputs'],result
  for n,h in job['inputs'].items():assert digest(edge/'input'/n)==h,n
  assert report['status']=='NATIVE_DIAGNOSTIC_EDGES_SANITIZERS_PASS'
  runs={r['mode']:r for r in report['runs']};assert set(runs)=={'enabled','default','zero','assert'}
  assert runs['enabled']['stdout']=='GRD_EDGE_PASS 648\n' and runs['enabled']['exit_code']==0
  for m in ['default','zero']:assert runs[m]['exit_code']==0 and runs[m]['stdout']=='GRD_EDGE_DISABLED_PASS\n'
  assert runs['assert']['exit_code']!=0 and not runs['assert']['stdout']
  for m,r in runs.items():
   assert digest(a/(m+'.test'))==r['sha256']
   assert (a/(m+'.stdout')).read_text()==r['stdout']
  for n,h in json.loads((task/'source-hashes.json').read_text()).items():assert digest(task/n)==h,n
  assert not existing(),'Unexpected concurrent same-project submission'
  receipt={'edge_job':edge.name,'edge_result_sha256':digest(a/'result.json'),'edge_report_sha256':digest(a/'report.json'),'source_hashes_verified':True,'status':'EDGE_DEPENDENCY_PASS_SUBMITTING_A53'}
  (task/'dependency-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
  # Never retry this subprocess if its outcome is ambiguous; inspect queue first.
  subprocess.run(['python3',str(home/'graviq-plock/scripts/worker.py'),'submit',str(task/'task.json')],check=True)
  print('A53_SUBMITTED_ONCE',flush=True);break
 time.sleep(20)
else:raise TimeoutError('Edge dependency still pending after 80 minutes; no A53 submission')
