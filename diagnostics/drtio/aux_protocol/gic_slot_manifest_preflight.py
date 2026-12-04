# SPDX-License-Identifier: LGPL-3.0-or-later
"""Pure manifest preflight ONLY: no ELF/mapping semantics or live admission."""
from dataclasses import dataclass
import hashlib
import re
MAX=(1<<64)-1
STATIC={'image_sha256','linker_sha256','map_sha256','slot_symbol','section','section_type','section_flags','allocation_begin','allocation_end','slot_begin','slot_bytes','slot_alignment','translation_granule_bytes','cache_line_bytes','visibility_granule_bytes','visibility_granule_evidence_sha256','exclusive_owner_evidence_sha256','excluded_ranges','mapping_evidence_sha256'}
LIVE={'board_identity','lease_evidence_sha256','loaded_image_evidence_sha256','cpu_context_evidence_sha256','transaction_view_evidence_sha256','reader_identity','reader_visibility_evidence_sha256','post_fault_reader_liveness_evidence_sha256','publication_ordering_evidence_sha256','initialization_evidence_sha256','reset_or_reload_since_initialization','record_session_evidence_sha256'}
CLAIMS={'static_reservation_validated','cache_visibility_validated','post_fault_retrieval_validated','hardware_admitted','recovery_admitted'}
BLOBS={'image_sha256':'image','linker_sha256':'linker','map_sha256':'map','visibility_granule_evidence_sha256':'granules','exclusive_owner_evidence_sha256':'owner','mapping_evidence_sha256':'mapping'}
@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    footprint: tuple[int,int] | None = None
    mapping_span: tuple[int,int] | None = None
    static_reservation_validated: bool = False
    cache_visibility_validated: bool = False
    hardware_admitted: bool = False
    recovery_admitted: bool = False
class Invalid(Exception): pass
class Refuse(Exception): pass

def require(ok,reason):
    if not ok: raise Invalid(reason)
def known(ok,reason):
    if not ok: raise Refuse(reason)
def number(x):
    require(type(x) is int and 0<=x<=MAX,'unsigned64 integer required')
    return x
def interval(a,b):
    a,b=number(a),number(b);require(a<b,'empty or inverted range');return a,b
def round_span(begin,end,granule):
    g=number(granule);require(g>0,'zero granule')
    lo=(begin//g)*g;hi=((end+g-1)//g)*g
    require(hi<=MAX,'granule rounding overflow');return lo,hi

def validate(manifest,artifacts):
    """Inputs are explicit Python data/bytes; no paths, commands or I/O.

    Matching an opaque evidence hash verifies bytes only, not ownership,
    actual granules, ELF identity, mappings or credibility of the statement.
    Even the best result is PREFLIGHT_ONLY, never STATIC_RESERVATION_VALID.
    """
    try:
        require(type(manifest) is dict and set(manifest)=={'schema','purpose','status','static','live','claims'},'root fields')
        require(type(manifest['schema']) is int and manifest['schema']==1,'schema')
        require(manifest['purpose']=='diagnostic-slot-evidence-only','purpose')
        require(manifest['status'] in ('UNQUALIFIED_TEMPLATE','OFFLINE_CANDIDATE'),'status')
        s,l,c=manifest['static'],manifest['live'],manifest['claims']
        for obj,keys in [(s,STATIC),(l,LIVE),(c,CLAIMS)]:require(type(obj) is dict and set(obj)==keys,'unknown or missing fields')
        require(all(type(c[k]) is bool for k in CLAIMS),'claim type')
        known(not any(c.values()),'affirmative claims unsupported')
        require(l['reset_or_reload_since_initialization'] is None or type(l['reset_or_reload_since_initialization']) is bool,'reset type')
        known(l['reset_or_reload_since_initialization'] is not True,'reset/reload invalidates session')
        known(all(v is None for v in l.values()),'live declarations require separate validation')
        known(manifest['status']=='OFFLINE_CANDIDATE','unqualified template')
        known(all(s[k] is not None for k in STATIC),'missing static evidence')
        require(type(artifacts) is dict and set(artifacts)==set(BLOBS.values()),'artifact fields')
        for key,name in BLOBS.items():
            require(type(s[key]) is str and re.fullmatch('[0-9a-f]{64}',s[key]) is not None,'digest format')
            require(type(artifacts[name]) is bytes and len(artifacts[name])>0,'opaque evidence bytes required')
            known(hashlib.sha256(artifacts[name]).hexdigest()==s[key],'artifact hash mismatch: '+name)
        for k in ['slot_symbol','section']:require(type(s[k]) is str and bool(s[k]) and '\x00' not in s[k],'symbol/section name')
        require(type(s['section_type']) is int and s['section_type'] in (1,8),'section type')
        require(type(s['section_flags']) is int and s['section_flags']==3,'writable alloc section flags required')
        require(number(s['slot_bytes'])==344 and number(s['slot_alignment'])==8,'bound ABI')
        begin=number(s['slot_begin']);require(begin%8==0,'slot alignment')
        require(begin<=MAX-344,'slot extent overflow');end=begin+344
        a,b=interval(s['allocation_begin'],s['allocation_end']);known(a<=begin<end<=b,'slot outside allocation')
        footprints=[round_span(begin,end,s[k]) for k in ('cache_line_bytes','visibility_granule_bytes')]
        lo=min(x[0] for x in footprints);hi=max(x[1] for x in footprints)
        known(a<=lo<hi<=b,'granule footprint outside allocation')
        mapping=round_span(begin,end,s['translation_granule_bytes'])
        require(type(s['excluded_ranges']) is list,'missing exclusion inventory')
        # Empty lists are explicit declarations, not proof the inventory is complete.
        for item in s['excluded_ranges']:
            require(type(item) is dict and set(item)=={'begin','end','owner'},'exclusion fields')
            require(type(item['owner']) is str and bool(item['owner']),'excluded owner')
            x,y=interval(item['begin'],item['end']);known(not(lo<y and x<hi),'excluded range overlaps footprint')
        return Result('PREFLIGHT_ONLY','ELF symbol/section/program-header, map/linker ownership and actual mapping/granule semantics still unverified', (lo,hi),mapping)
    except Invalid as exc:return Result('INVALID_INPUT',str(exc))
    except Refuse as exc:return Result('STATIC_REFUSED',str(exc))
