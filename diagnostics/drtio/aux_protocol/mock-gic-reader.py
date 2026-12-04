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
