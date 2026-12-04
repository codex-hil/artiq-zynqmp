#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Offline callback prototype. No hardware backend, bank switching or admission."""
import importlib.util
from pathlib import Path
_spec=importlib.util.spec_from_file_location('gic_validator',Path(__file__).with_name('validate-gic-snapshot.py'))
v=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(v)

def read_mock_bank(read, *, view, current_el=3, daif=0):
 """Callback accepts (declared view, address); exceptions abort without a result.

 This API only constructs synthetic data. View labels do not select/authenticate
 a security bank. Callback side effects cannot be contained by this prototype.
 """
 v.require(view in ('secure','nonsecure'),'invalid declared view')
 v.require(type(current_el) is int and current_el in (1,2,3),'invalid EL')
 v.uint(daif,64,'daif')
 reads=[]
 def get(address, allowed):
  v.require(address in allowed and address not in v.FORBIDDEN,'forbidden address')
  v.require(address not in reads,'duplicate address')
  value=v.uint(read(view,address),32,'callback register')
  reads.append(address)
  return value
 typer=get(v.DIST+4,{v.DIST+4})
 count=v.irq_count(typer);allowed=v.addresses(count)
 bank={'view':view,'cpu':0,'current_el':current_el,'daif':daif,
       'view_provenance':'SYNTHETIC callback only; no bank selected or authenticated'}
 for name,offset,bits in [('ctlr',0,32),('pmr',4,8),('bpr',8,3),('abpr',0x1c,3),('rpr',0x14,8)]:
  bank[name]=v.uint(get(v.CPU+offset,allowed),bits,name)
 d={'typer':typer,'ctlr':get(v.DIST,allowed)}
 for name,offset,perword in [('enable',0x100,32),('group',0x80,32),('priority',0x400,4),('target',0x800,4),('config',0xc00,16)]:
  d[name]=[get(v.DIST+offset+4*i,allowed) for i in range((count+perword-1)//perword)]
 bank.update(distributor=d,read_addresses=reads)
 # Reuse structural validation (including reserved bits) without claiming a
 # second independent capture. The actual caller must obtain both bookends.
 other=dict(bank,view='nonsecure' if view=='secure' else 'secure')
 v.sample({'banks':[bank,other]},'synthetic-reader')
 return bank

def mock_bookends(read, *, image_sha256, context):
 """Four independent mock bank reads; return only after full validation.

 read(bookend, view, address) and context(bookend, view) are mock callbacks.
 No files are published here. Exceptions propagate. Matching samples do not
 exclude ABA changes, and caller-supplied contexts are not authenticated.
 """
 v.require(type(image_sha256) is str and len(image_sha256)==64 and
           all(c in '0123456789abcdef' for c in image_sha256),'invalid image digest')
 data={'schema':'gic400-snapshot-v1','kind':'synthetic','capture_id':'MOCK_BOOKENDS',
       'board_serial':'210383B7F02DA','image_sha256':image_sha256,'cpu':0,
       'canonical_lease':'/home/codex-hil/.cache/genesys-210383B7F02DA.lock',
       'transport':'NONE: mock callbacks only',
       'started_utc':'2026-12-04T00:00:00Z','ended_utc':'2026-12-04T00:00:00Z'}
 for phase in ('before','after'):
  banks=[]
  for view in ('secure','nonsecure'):
   ctx=context(phase,view)
   v.require(type(ctx) is dict and set(ctx)=={'current_el','daif'},'mock context fields invalid')
   banks.append(read_mock_bank(lambda address_view,address:read(phase,address_view,address),view=view,**ctx))
  data[phase]={'banks':banks}
  v.sample(data[phase],phase)
 result=v.validate(data,image_sha256)
 return data,result
