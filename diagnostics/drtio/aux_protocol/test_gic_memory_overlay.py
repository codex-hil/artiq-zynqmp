# SPDX-License-Identifier: LGPL-3.0-or-later
import copy,dataclasses,hashlib,json,os,pathlib
from gic_memory_overlay import assess,CLASSES,MAX
count=0
HASH='0'*64

def row(a,b,identity='r',kind='SYNTHETIC'):
    return dict(id=identity,owner='declared test owner',evidence_class=kind,begin=a,end=b,source_digest=HASH)
def inventory(rows):return dict(schema=1,complete=False,ranges=rows)
def check(candidate,granules,inv,expected=None):
    global count
    before=copy.deepcopy((candidate,granules,inv));r=assess(candidate,granules,inv)
    assert (candidate,granules,inv)==before
    assert not r.inventory_complete and not r.allocation_admitted and not r.hardware_admitted
    if expected:assert r.status==expected,r
    count+=1;return r
# Independent exact interval oracle, including non-power-of-two footprints.
for begin in range(0x1000,0x1080,8):
 for length in [1,8,64,344]:
  for g in [1,8,32,64,96,128]:
   for h in [1,64,96]:
    end=begin+length;lo=min(begin-begin%g,begin-begin%h);hi=max(end+(-end)%g,end+(-end)%h)
    candidates=[(lo-8,lo),(hi,hi+8),(lo,lo+1),(hi-1,hi),(begin,end)]
    rows=[row(a,b,str(i)) for i,(a,b) in enumerate(candidates)]
    r=check(dict(begin=begin,end=end),[g,h],inventory(rows),'RECORDED_CONFLICTS')
    assert r.footprint==(lo,hi)
    expected={str(i) for i,(a,b) in enumerate(candidates) if lo<b and a<hi};assert {c.identity for c in r.conflicts}==expected
    for c in r.conflicts:
      a,b=c.interval;assert c.payload_overlap==(begin<b and a<end) and c.evidence_class=='SYNTHETIC'
# Preserve overlapping entries with distinct sources, don't flatten provenance.
for kind in CLASSES:
 rows=[row(0x1000,0x1100,'first',kind),row(0x1000,0x1100,'second',kind)]
 r=check(dict(begin=0x1008,end=0x1010),[64],inventory(rows),'RECORDED_CONFLICTS');assert len(r.conflicts)==2
 assert all(c.evidence_class==kind for c in r.conflicts)
check(dict(begin=0x1000,end=0x1100),[64],inventory([]),'NO_RECORDED_COLLISION_UNQUALIFIED')
base=dict(begin=0x1000,end=0x1100);inv=inventory([row(0x2000,0x2100)])
for key in ['begin','end']:
 for bad in [True,False,-1,MAX+1,1.5,'1000',None]:
  c=dict(base);c[key]=bad;check(c,[64],inv,'INVALID_INPUT')
for g in [0,-1,MAX+1,True,'64',None]:check(base,[g],inv,'INVALID_INPUT')
for c in [dict(begin=1,end=1),dict(begin=2,end=1),dict(begin=MAX-7,end=MAX)]:check(c,[64],inv,'INVALID_INPUT')
for key,bad in [('complete',True),('complete',0),('schema',True),('schema',2),('ranges',None)]:
 n=copy.deepcopy(inv);n[key]=bad;check(base,[64],n,'INVALID_INPUT')
for field in list(inv['ranges'][0]):
 n=copy.deepcopy(inv);del n['ranges'][0][field];check(base,[64],n,'INVALID_INPUT')
for field,bad in [('evidence_class','TRUST_ME'),('source_digest','x'*64),('owner',''),('begin',True),('end',MAX+1)]:
 n=copy.deepcopy(inv);n['ranges'][0][field]=bad;check(base,[64],n,'INVALID_INPUT')
n=copy.deepcopy(inv);n['ranges']*=2;check(base,[64],n,'INVALID_INPUT')
n=copy.deepcopy(inv);n['ranges'].append(dict(row(0,0),id='late-invalid'))
# Validate the complete inventory before reporting even an early conflict.
check(dict(begin=0x2000,end=0x2008),[64],n,'INVALID_INPUT')
# Actual retained/declared inventory: probe known occupied locations only.
p=pathlib.Path('exclusions.json');raw=p.read_bytes();binding=json.loads(pathlib.Path('exclusions-binding.json').read_text());assert hashlib.sha256(raw).hexdigest()==binding['sha256']
source=json.loads(raw);rows=[]
for i,r in enumerate(source['additional_exclusions']):rows.append(dict(id='declared-'+str(i),owner=r['owner'],evidence_class=r['confidence'],begin=r['begin'],end=r['end'],source_digest=binding['sha256']))
for group in ['cpu0_loads','worker_loads','bridge_loads']:
 for i,r in enumerate(source[group]):rows.append(dict(id=group+'-'+str(i),owner=group,evidence_class='RETAINED_ELF',begin=r['begin'],end=r['end'],source_digest=binding['sha256']))
actual=inventory(rows);assert source['exclusions_complete'] is False
for r in rows:
 v=check(dict(begin=r['begin'],end=r['begin']+8),[8],actual,'RECORDED_CONFLICTS');assert r['id'] in {c.identity for c in v.conflicts}
# Nothing authorizes a free-region query or claims complete current hardware use.
if os.environ.get('GMO_FORCE_FAILURE'):assert assess(base,[64],inventory([])).allocation_admitted
report={'status':'PARTIAL_MEMORY_OVERLAY_PASS','controls':count,'actual_inventory_rows':len(rows),'allocation_admitted':False,'hardware_access':False,'free_regions_searched':False,'evidence_classes_preserved':True,'limits':['Single explicit candidate, partial inventory only','Actual inventory probes target occupied ranges only; no allocation selected']}
pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'],'overlay-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
