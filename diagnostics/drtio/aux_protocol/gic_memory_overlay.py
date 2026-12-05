# SPDX-License-Identifier: LGPL-3.0-or-later
"""Pure single-candidate interval report, never a free-region finder."""
from dataclasses import dataclass
import re
MAX=(1<<64)-1
CLASSES={'RETAINED_ELF','RETAINED_SYMBOLS_PLUS_CURRENT_SOURCE','RETAINED_CPU0_SOURCE','CURRENT_RESTORE_SCRIPT_INTERPRETATION','CURRENT_SOURCE_DECLARATION','SYNTHETIC'}
@dataclass(frozen=True)
class Conflict:
    identity: str
    owner: str
    evidence_class: str
    interval: tuple[int,int]
    source_digest: str
    payload_overlap: bool
    footprint_overlap: bool
@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    footprint: tuple[int,int] | None = None
    conflicts: tuple[Conflict,...] = ()
    inventory_complete: bool = False
    allocation_admitted: bool = False
    hardware_admitted: bool = False
class Invalid(Exception):pass

def need(ok,reason):
    if not ok:raise Invalid(reason)
def integer(x):
    need(type(x) is int and 0<=x<=MAX,'unsigned64 integer required');return x
def span(a,b):
    a,b=integer(a),integer(b);need(a<b,'empty or reversed interval');return a,b
def text(s):need(type(s) is str and 0<len(s)<=512 and '\0' not in s,'text field');return s

def assess(candidate,granules,inventory):
    """Granules/owners are declarations only. Hash references aren't authentication.

    Callers explicitly provide one candidate, not an instruction to scan RAM.
    No absence-of-collision result grants allocation or complete coverage.
    """
    try:
        need(type(candidate) is dict and set(candidate)=={'begin','end'},'candidate fields')
        begin,end=span(candidate['begin'],candidate['end'])
        need(type(granules) is list and 1<=len(granules)<=8,'granules list')
        footprints=[]
        for g in granules:
            g=integer(g);need(g>0,'zero granule');lo=begin//g*g;hi=((end+g-1)//g)*g
            need(hi<=MAX,'footprint rounding overflow');footprints.append((lo,hi))
        lo=min(v[0] for v in footprints);hi=max(v[1] for v in footprints)
        need(type(inventory) is dict and set(inventory)=={'schema','complete','ranges'},'inventory fields')
        need(type(inventory['schema']) is int and inventory['schema']==1,'schema')
        need(inventory['complete'] is False,'complete inventory not established by this reporter')
        rows=inventory['ranges'];need(type(rows) is list and len(rows)<=4096,'ranges list')
        ids=set();validated=[]
        for row in rows:
            need(type(row) is dict and set(row)=={'id','owner','evidence_class','begin','end','source_digest'},'range fields')
            identity=text(row['id']);need(identity not in ids,'duplicate identity');ids.add(identity)
            owner=text(row['owner']);kind=text(row['evidence_class']);need(kind in CLASSES,'unknown evidence class')
            digest=row['source_digest'];need(type(digest) is str and re.fullmatch('[0-9a-f]{64}',digest) is not None,'digest format')
            a,b=span(row['begin'],row['end']);validated.append((identity,owner,kind,a,b,digest))
        conflicts=[]
        for identity,owner,kind,a,b,digest in validated:
            if lo<b and a<hi:
                conflicts.append(Conflict(identity,owner,kind,(a,b),digest,begin<b and a<end,True))
        conflicts.sort(key=lambda c:(c.interval,c.identity))
        return Result('RECORDED_CONFLICTS' if conflicts else 'NO_RECORDED_COLLISION_UNQUALIFIED','Partial declarations only; ownership, inventory completeness, granules and live state remain unverified',(lo,hi),tuple(conflicts))
    except Invalid as exc:return Result('INVALID_INPUT',str(exc))
