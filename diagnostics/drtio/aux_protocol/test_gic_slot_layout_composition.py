# SPDX-License-Identifier: LGPL-3.0-or-later
import copy,hashlib,json,os,pathlib,struct
from gic_slot_layout_composition import evaluate
from gic_slot_manifest_preflight import BLOBS
from gic_slot_layout_fixtures import fixture
count=0

def candidate(nobits=False):
    image,meta=fixture(nobits);m=json.loads(pathlib.Path('gic_slot_manifest_unqualified.json').read_text());m['status']='OFFLINE_CANDIDATE'
    m['static'].update(slot_symbol='synthetic_slot',section='.slot',section_type=8 if nobits else 1,section_flags=3,allocation_begin=0x10000,allocation_end=0x10200,slot_begin=0x10000,translation_granule_bytes=4096,cache_line_bytes=64,visibility_granule_bytes=64,excluded_ranges=[])
    a={n:('SYNTHETIC '+n).encode() for n in BLOBS.values()};a['image']=image
    for k,n in BLOBS.items():m['static'][k]=hashlib.sha256(a[n]).hexdigest()
    return m,a,meta

def check(m,a,good=False):
    global count
    before=copy.deepcopy((m,a));v=evaluate(m,a);assert (m,a)==before
    assert not v.static_reservation_validated and not v.cache_visibility_validated and not v.hardware_admitted and not v.recovery_admitted
    assert v.status==('COMBINED_LAYOUT_ONLY' if good else 'REFUSED'),v
    count+=1;return v
for nobits in [False,True]:
    m,a,meta=candidate(nobits);v=check(m,a,True);assert v.slot==(0x10000,0x10158) and v.footprint==(0x10000,0x10180)
    # Independently valid component descriptors must match the exact same section.
    n=copy.deepcopy(m);n['static']['section_type']=1 if nobits else 8;check(n,a)
    for key,value in [('slot_symbol','absent'),('section','.wrong'),('slot_begin',0x10008),('allocation_begin',0x10008),('allocation_end',0x10170)]:
        n=copy.deepcopy(m);n['static'][key]=value;check(n,a)
    # Stale image hash, then changed symbol with a newly matching hash.
    b=bytearray(a['image']);struct.pack_into('<Q',b,meta['symbol']+8,0x10008);new=dict(a,image=bytes(b));check(m,new)
    n=copy.deepcopy(m);n['static']['image_sha256']=hashlib.sha256(new['image']).hexdigest();check(n,new)
    # Neighbor touches exact slot end yet shares its final cache line.
    b=bytearray(a['image']);struct.pack_into('<Q',b,meta['sh']+2*64+16,0x10158);struct.pack_into('<Q',b,meta['sh']+2*64+48,8)
    new=dict(a,image=bytes(b));n=copy.deepcopy(m);n['static']['image_sha256']=hashlib.sha256(new['image']).hexdigest();r=check(n,new);assert 'shares footprint' in r.reason
    # A second object inside the same section can share the footprint too.
    bobj=bytearray(a['image']);table=struct.unpack_from('<Q',bobj,meta['sh']+5*64+24)[0]
    sy=bytes(bobj[table:table+48])+struct.pack('<IBBHQQ',16,0x11,0,1,0x10158,8)
    syoff=len(bobj);bobj+=sy;struct.pack_into('<Q',bobj,meta['sh']+5*64+24,syoff);struct.pack_into('<Q',bobj,meta['sh']+5*64+32,72)
    objart=dict(a,image=bytes(bobj));objmanifest=copy.deepcopy(m);objmanifest['static']['image_sha256']=hashlib.sha256(objart['image']).hexdigest()
    r=check(objmanifest,objart);assert 'object:other' in r.reason
    # Put neighbor exactly on footprint end: no sharing (raw-section checks too).
    struct.pack_into('<Q',b,meta['sh']+2*64+16,0x10180);new=dict(a,image=bytes(b));n['static']['image_sha256']=hashlib.sha256(new['image']).hexdigest();check(n,new,True)
    # Entire section must fit even if all344 slot bytes fit allocation.
    b=bytearray(a['image']);struct.pack_into('<Q',b,meta['sh']+64+32,512)
    new=dict(a,image=bytes(b));n=copy.deepcopy(m);n['static'].update(image_sha256=hashlib.sha256(new['image']).hexdigest(),allocation_end=0x10180)
    check(n,new)
    for cache in [1,8,32,64,96,128,256]:
      for visible in [1,8,64,96,128]:
        n=copy.deepcopy(m);n['static'].update(cache_line_bytes=cache,visibility_granule_bytes=visible,allocation_begin=0xff00,allocation_end=0x10400)
        check(n,a,True)
    for key in m['claims']:
      n=copy.deepcopy(m);n['claims'][key]=True;check(n,a)
    for key in BLOBS:
      for bit in range(256):
        n=copy.deepcopy(m);digest=bytearray.fromhex(n['static'][key]);digest[bit//8]^=1<<(bit%8);n['static'][key]=digest.hex();check(n,a)
# Real retained file remains a missing-slot negative even after hash is rebound.
m,a,_=candidate();a['image']=pathlib.Path('retained.elf').read_bytes();binding=json.loads(pathlib.Path('retained-binding.json').read_text());assert hashlib.sha256(a['image']).hexdigest()==binding['sha256'];m['static']['image_sha256']=binding['sha256'];check(m,a)
if os.environ.get('GSC_FORCE_FAILURE'):assert evaluate(*candidate()[:2]).hardware_admitted
report={'status':'COMBINED_SLOT_LAYOUT_PASS','controls':count,'positive_result':'COMBINED_LAYOUT_ONLY','retained_missing_slot_refused':True,'static_reservation_validated':False,'hardware_admitted':False,'limits':['Synthetic fixtures and opaque ownership/mapping statements','No map/linker/MMU/live semantics or real address reservation']}
pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'],'composition-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
