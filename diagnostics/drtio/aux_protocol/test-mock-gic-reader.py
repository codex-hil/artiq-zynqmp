#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Exhaustive callback failure boundaries; synthetic RAM values only."""
import argparse,importlib.util,json
from pathlib import Path
s=importlib.util.spec_from_file_location('reader',Path(__file__).with_name('mock-gic-reader.py'))
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
checks=0
for typer in (0,6,31):
 for view in ('secure','nonsecure'):
  count=r.v.irq_count(typer);allowed=r.v.addresses(count)
  def value(address):return typer if address==r.v.DIST+4 else 0
  calls=[]
  def good(label,address):
   assert label==view and address in allowed and address not in r.v.FORBIDDEN
   calls.append(address);return value(address)
  bank=r.read_mock_bank(good,view=view)
  assert len(calls)==len(allowed) and set(calls)==allowed and calls[0]==r.v.DIST+4
  assert bank['read_addresses']==calls
  checks+=1
  for boundary in range(len(calls)):
   for invalid in ('exception','bool','negative','overflow'):
    seen=[]
    def fail(label,address):
     assert address in allowed and address not in r.v.FORBIDDEN
     seen.append(address)
     if len(seen)-1==boundary:
      if invalid=='exception':raise OSError('synthetic read failure')
      return {'bool':True,'negative':-1,'overflow':1<<32}[invalid]
     return value(address)
    try:r.read_mock_bank(fail,view=view)
    except (ValueError,OSError):pass
    else:raise AssertionError('failed callback published result')
    assert seen==calls[:boundary+1]
    checks+=1
# Metadata rejects before any callback, including bool EL/DAIF.
for kwargs in ({'view':'unknown'},{'view':'secure','current_el':True},{'view':'secure','daif':True}):
 def forbidden(*args):raise AssertionError('unexpected callback')
 try:r.read_mock_bank(forbidden,**kwargs)
 except ValueError:checks+=1
 else:raise AssertionError('bad metadata accepted')
# Complete synthetic reader output must pass the independent file schema.
import copy
banks=[r.read_mock_bank(lambda label,address:6 if address==r.v.DIST+4 else 0,view=view) for view in ('secure','nonsecure')]
sample={'banks':banks}
data={'schema':'gic400-snapshot-v1','kind':'synthetic','capture_id':'MOCK_ONLY','board_serial':'210383B7F02DA','image_sha256':'a'*64,'cpu':0,'canonical_lease':'/home/codex-hil/.cache/genesys-210383B7F02DA.lock','transport':'NONE: mock callback','started_utc':'2026-12-04T00:00:00Z','ended_utc':'2026-12-04T00:00:01Z','before':sample,'after':copy.deepcopy(sample)}
result=r.v.validate(data,'a'*64)
assert result['structurally_complete'] and not result['hardware_admitted'] and not result['runtime_admitted']
checks+=1
for address,bad in ((r.v.CPU+4,256),(r.v.CPU+8,8),(r.v.CPU+0x1c,8),(r.v.CPU+0x14,256),(r.v.DIST+0x100+31*4,1<<31)):
 def narrow(label,addr):return 31 if addr==r.v.DIST+4 else bad if addr==address else 0
 try:r.read_mock_bank(narrow,view='secure')
 except ValueError:checks+=1
 else:raise AssertionError('reserved/narrow register accepted')
a.output.parent.mkdir(parents=True,exist_ok=True)
a.output.write_text(json.dumps({'status':'PASS','checks':checks,'hardware_admitted':False,'runtime_admitted':False,'scope':'Synthetic callbacks only; no collector/backend or live bank selection'},indent=2)+'\n')
print('PASS',checks)
