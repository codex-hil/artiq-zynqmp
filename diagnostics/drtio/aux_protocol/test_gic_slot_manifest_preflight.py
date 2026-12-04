# SPDX-License-Identifier: LGPL-3.0-or-later
import copy,hashlib,json,os,pathlib
from gic_slot_manifest_preflight import validate,MAX,BLOBS
root=pathlib.Path.cwd();template=json.loads((root/'gic_slot_manifest_unqualified.json').read_text())
artifacts={n:('SYNTHETIC OPAQUE '+n).encode() for n in BLOBS.values()}
base=copy.deepcopy(template);base['status']='OFFLINE_CANDIDATE';s=base['static']
s.update(slot_symbol='synthetic_slot',section='.synthetic_diag',section_type=8,section_flags=3,allocation_begin=0x10000,allocation_end=0x10200,slot_begin=0x10000,translation_granule_bytes=4096,cache_line_bytes=64,visibility_granule_bytes=64,excluded_ranges=[{'begin':0,'end':0x10000,'owner':'synthetic preceding'},{'begin':0x10200,'end':0x10400,'owner':'synthetic following'}])
for k,n in BLOBS.items():s[k]=hashlib.sha256(artifacts[n]).hexdigest()
count=0

def check(m,a=artifacts,expected=None):
 global count
 before=copy.deepcopy(m);ab=copy.deepcopy(a);v=validate(m,a)
 assert m==before and a==ab
 assert not v.static_reservation_validated and not v.cache_visibility_validated and not v.hardware_admitted and not v.recovery_admitted
 assert v.status in {'INVALID_INPUT','STATIC_REFUSED','PREFLIGHT_ONLY'}
 if expected:assert v.status==expected,(v,expected)
 count+=1;return v
assert check(base,expected='PREFLIGHT_ONLY').footprint==(0x10000,0x10180)
check(template,{},'STATIC_REFUSED')
for key in list(base):
 m=copy.deepcopy(base);del m[key];check(m,expected='INVALID_INPUT')
for group in ['static','live','claims']:
 for key in list(base[group]):
  m=copy.deepcopy(base);del m[group][key];check(m,expected='INVALID_INPUT')
 m=copy.deepcopy(base);m[group]['unknown']=0;check(m,expected='INVALID_INPUT')
for key in base['claims']:
 for value in [True,1,None,'true']:
  m=copy.deepcopy(base);m['claims'][key]=value;check(m,expected='STATIC_REFUSED' if value is True else 'INVALID_INPUT')
for key in ['allocation_begin','allocation_end','slot_begin','slot_bytes','slot_alignment','translation_granule_bytes','cache_line_bytes','visibility_granule_bytes']:
 for value in [-1,MAX+1,True,False,1.5,'64',[],{}]:
  m=copy.deepcopy(base);m['static'][key]=value;check(m,expected='INVALID_INPUT')
for key in BLOBS:
 for bit in range(256):
  m=copy.deepcopy(base);v=bytearray.fromhex(m['static'][key]);v[bit//8]^=1<<(bit%8);m['static'][key]=v.hex();check(m,expected='STATIC_REFUSED')
for key in artifacts:
 a=copy.deepcopy(artifacts);a[key]+=b' changed';check(base,a,'STATIC_REFUSED')
# Endpoint oracle uses exact interval arithmetic independent of validator helpers.
for begin in range(0x10000,0x10080,8):
 for cache in [1,8,32,64,96,128]:
  for visible in [1,64,96]:
   m=copy.deepcopy(base);m['static'].update(slot_begin=begin,cache_line_bytes=cache,visibility_granule_bytes=visible,allocation_begin=0xff00,allocation_end=0x10400,excluded_ranges=[])
   r=check(m,expected='PREFLIGHT_ONLY');end=begin+344
   expected=(min(begin-begin%cache,begin-begin%visible),max(end+(-end)%cache,end+(-end)%visible));assert r.footprint==expected
   for side in ['before','after','touch-left','touch-right','inside']:
    n=copy.deepcopy(m);lo,hi=expected
    interval={'before':(lo-16,lo-8),'after':(hi+8,hi+16),'touch-left':(lo-8,lo),'touch-right':(hi,hi+8),'inside':(lo,lo+1)}[side]
    n['static']['excluded_ranges']=[dict(begin=interval[0],end=interval[1],owner='synthetic')]
    check(n,expected='STATIC_REFUSED' if side=='inside' else 'PREFLIGHT_ONLY')
for field,value in [('slot_begin',MAX-7),('allocation_begin',0x10100),('allocation_end',0x10160),('cache_line_bytes',0),('visibility_granule_bytes',MAX),('translation_granule_bytes',0)]:
 m=copy.deepcopy(base);m['static'][field]=value;r=check(m);assert r.status!='PREFLIGHT_ONLY'
for key in base['live']:
 m=copy.deepcopy(base);m['live'][key]=True if key=='reset_or_reload_since_initialization' else 'unsupported declaration';check(m,expected='STATIC_REFUSED')
# Four false positive claims must be caught by the actual claim checker.
for key in ['static_reservation_validated','cache_visibility_validated','hardware_admitted','recovery_admitted']:
 m=copy.deepcopy(base);m['claims'][key]=True;assert check(m).status!='PREFLIGHT_ONLY'
if os.environ.get('GSM_FORCE_FAILURE'):assert validate(base,artifacts).hardware_admitted
r={'status':'OFFLINE_MANIFEST_PREFLIGHT_PASS','controls':count,'positive_result':'PREFLIGHT_ONLY','elf_semantics_qualified':False,'live_admission':False,'fixtures':'SYNTHETIC OPAQUE BYTES; not valid ELF or actual reservations'}
pathlib.Path(os.environ['GRAVIQ_ARTIFACTS'],'preflight-report.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
