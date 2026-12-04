# SPDX-License-Identifier: LGPL-3.0-or-later
"""Independent explicit transition table and bounded operation histories."""
import dataclasses, hashlib, json, os, pathlib
from gic_publication_model import Slot, Result, step
DATA=bytes((i*17+3)&255 for i in range(328))
OLD=b'historical-output'
# Table intentionally independent of model branches; absent cells refuse.
TABLE={('EMPTY','begin'):('WRITING','BEGUN'),
       ('WRITING','finish'):('READY','PUBLISHED_UNVERIFIED'),
       ('WRITING','fail'):('FAILED','CAPTURE_FAILED'),
       ('WRITING','short'):('FAILED','CAPTURE_FAILED'),
       ('READY','take'):('TAKEN','TAKEN_UNVERIFIED')}
OPS=('begin','finish','fail','short','take','take_disabled','bad_contract','wrong_owner','rearm','unknown')
count=0

def invoke(s,op,out):
    return step(s, 'finish' if op in ('short','wrong_owner') else 'take' if op=='bad_contract' else op,
                out,owner=2 if op=='wrong_owner' else 1,
                payload=DATA[:-1] if op=='short' else DATA,contract_ok=op!='bad_contract')

def oracle(s,op,out):
    if op=='bad_contract': return Result(s,out,'INVALID')
    if s.state not in ('EMPTY','WRITING','READY','TAKEN','FAILED'): return Result(s,out,'INVALID')
    if op=='take_disabled': return Result(s,out,'DISABLED')
    cell=TABLE.get((s.state,op))
    if cell is None:return Result(s,out,'REFUSED')
    state,status=cell
    payload=DATA if state=='READY' else s.payload if state=='TAKEN' else None
    return Result(Slot(state,payload,1 if state=='WRITING' else None),DATA if state=='TAKEN' else out,status)

def verify(actual,expected):
    assert actual==expected,(actual,expected)

# Enumerate all operation histories to depth 4, including terminal states.
def histories(s,out,depth):
    global count
    if not depth:return
    for op in OPS:
        before=dataclasses.asdict(s);old=out
        actual=invoke(s,op,out);expected=oracle(s,op,out);verify(actual,expected)
        assert dataclasses.asdict(s)==before and out==old
        if actual.status!='TAKEN_UNVERIFIED':assert actual.output==out
        if s.state in ('TAKEN','FAILED'):assert actual.slot==s
        count+=1
        histories(actual.slot,actual.output,depth-1)

for initial in [Slot(),Slot('WRITING',None,1),Slot('READY',DATA),Slot('TAKEN',DATA),Slot('FAILED'),Slot('BOGUS'),Slot('')]:
    histories(initial,OLD,4)
# Capture failure consumes first attempt; nested/repeated begin cannot destroy it.
s=invoke(Slot(),'begin',OLD).slot
for op in ['begin','wrong_owner','rearm']:
    assert invoke(s,op,OLD).slot==s;count+=1
s=invoke(s,'fail',OLD).slot
assert invoke(s,'begin',OLD).slot==s;count+=1
# Copy immutable bytes from an explicitly mutable source, then poison that source.
source=bytearray(DATA);s=step(Slot('WRITING',None,1),'finish',OLD,payload=bytes(source)).slot
source[:]=b'\xde'*328;result=step(s,'take',OLD)
assert result.output==DATA and s.payload==DATA;count+=1
assert step(result.slot,'take',result.output).status=='REFUSED';count+=1
# Malformed published payload refuses without consuming READY or changing output.
for payload in [None,b'',DATA[:-1],bytearray(DATA)]:
    s=Slot('READY',payload);before=dataclasses.asdict(s);v=step(s,'take',OLD)
    assert v.slot==s and v.output==OLD and v.status=='INVALID' and dataclasses.asdict(s)==before;count+=1
# Mutant results must be caught by the same equality checker (not separate assertions).
mutants=[Result(Slot(),OLD,'BEGUN'), # silent rearm
         Result(Slot('FAILED'),OLD,'REFUSED'), # nested begin damages outer
         Result(Slot('TAKEN',DATA),DATA,'TAKEN_UNVERIFIED'), # failed take publishes stale
         Result(Slot('EMPTY'),OLD,'REFUSED')] # failure releases slot
expected=[oracle(Slot('TAKEN',DATA),'begin',OLD),oracle(Slot('WRITING',None,1),'begin',OLD),oracle(Slot('READY',DATA),'bad_contract',OLD),oracle(Slot('FAILED'),'begin',OLD)]
for m,e in zip(mutants,expected):
    try:verify(m,e)
    except AssertionError:pass
    else:raise AssertionError('mutant accepted')
if os.environ.get('GPM_FORCE_FAILURE'):verify(mutants[0],expected[0])
report={'status':'SERIALIZED_PUBLICATION_MODEL_PASS','controls':count,'mutants_refused':4,'history_depth':4,'operations':list(OPS),'hardware_access':False,'concurrency_proved':False,'capture_authenticated':False,'retrieval_backend_qualified':False}
pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'],'model-report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
