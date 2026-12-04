# SPDX-License-Identifier: LGPL-3.0-or-later
import hashlib,json,os,pathlib,struct
from gic_slot_elf_layout import inspect,MAX
out=pathlib.Path(os.environ['GRAVIQ_ARTIFACTS']);count=0

def fixture(nobits=False):
    data=bytearray(576);names=b'\0.slot\0.neighbor\0.shstrtab\0.strtab\0.symtab\0';st=b'\0synthetic_slot\0other\0'
    no=len(data);data+=names;so=len(data);data+=st
    while len(data)%8:data+=b'\0'
    sy=len(data);data+=bytes(24)+struct.pack('<IBBHQQ',1,0x11,0,1,0x10000,344)
    while len(data)%8:data+=b'\0'
    sh=len(data)
    rows=[(0,)*10,(1,8 if nobits else 1,3,0x10000,128,384,0,0,64,0),(7,1,3,0x11000,512,64,0,0,64,0),(17,3,0,0,no,len(names),0,0,1,0),(27,3,0,0,so,len(st),0,0,1,0),(35,2,0,0,sy,48,4,1,8,24)]
    for row in rows:data+=struct.pack('<IIQQQQIIQQ',*row)
    data[:16]=b'\x7fELF\x02\x01\x01'+bytes(9)
    struct.pack_into('<HHIQQQIHHHHHH',data,16,2,183,1,0,64,sh,0,64,56,1,64,6,3)
    struct.pack_into('<IIQQQQQQ',data,64,1,6,128,0x10000,0x10000,0 if nobits else 384,384,64)
    return bytes(data),{'sh':sh,'symbol':sy+24}

def check(image,expected=None,digest=None,address=0x10000,symbol='synthetic_slot',section='.slot'):
    global count
    before=image;r=inspect(image,digest or hashlib.sha256(image).hexdigest(),symbol,section,address)
    assert image==before and not r.static_reservation_validated and not r.hardware_admitted and not r.recovery_admitted
    assert r.status in ('INVALID_INPUT','LAYOUT_REFUSED','ELF_LAYOUT_ONLY')
    if expected:assert r.status==expected,(r,expected)
    count+=1;return r

for nobits in [False,True]:
 image,m=fixture(nobits);assert check(image,'ELF_LAYOUT_ONLY').slot==(0x10000,0x10158)
 for size in range(len(image)):
    check(image[:size],'INVALID_INPUT')
 # Individual strict descriptor mutations, with matching hash to reach parser.
 patches=[(18,'H',62,'INVALID_INPUT'),(32,'Q',MAX,'INVALID_INPUT'),(40,'Q',MAX,'INVALID_INPUT'),(56,'H',65,'INVALID_INPUT'),(60,'H',4097,'INVALID_INPUT'),
 (m['sh']+64+8,'Q',7,'LAYOUT_REFUSED'),(m['sh']+64+32,'Q',343,'LAYOUT_REFUSED'),
 (m['symbol']+4,'B',0x12,'LAYOUT_REFUSED'),(m['symbol']+5,'B',1,'LAYOUT_REFUSED'),(m['symbol']+6,'H',0,'LAYOUT_REFUSED'),(m['symbol']+8,'Q',0x10008,'LAYOUT_REFUSED'),(m['symbol']+16,'Q',343,'LAYOUT_REFUSED'),
 (64+4,'I',7,'LAYOUT_REFUSED'),(64+24,'Q',0x20000,'LAYOUT_REFUSED'),(64+40,'Q',343,'INVALID_INPUT' if not nobits else 'LAYOUT_REFUSED'),
 (m['sh']+2*64+16,'Q',0x10040,'LAYOUT_REFUSED'),(m['sh']+5*64+40,'I',0,'INVALID_INPUT')]
 for offset,fmt,value,expected in patches:
    b=bytearray(image);struct.pack_into('<'+fmt,b,offset,value);check(bytes(b),expected)
 check(image,'LAYOUT_REFUSED',symbol='absent_slot');check(image,'LAYOUT_REFUSED',section='.absent')
 check(image,'LAYOUT_REFUSED',address=0x10008)
 for addr in [True,-1,MAX+1,0x10001]:check(image,'INVALID_INPUT',address=addr)
 for bit in range(256):
    digest=bytearray.fromhex(hashlib.sha256(image).hexdigest());digest[bit//8]^=1<<(bit%8);check(image,'LAYOUT_REFUSED',digest=digest.hex())
 # Deterministic bounded byte mutations: all must return a non-admitting result.
 for offset in range(0,len(image),7):
    for bit in range(8):
      b=bytearray(image);b[offset]^=1<<bit;check(bytes(b))
# Actual retained image is a negative, without making up a reservation/address.
retained=pathlib.Path('retained.elf').read_bytes();binding=json.loads(pathlib.Path('retained-binding.json').read_text())
assert hashlib.sha256(retained).hexdigest()==binding['sha256']
r=check(retained,'LAYOUT_REFUSED',symbol='gpr_diagnostic_slot_not_installed')
assert r.reason=='slot symbol absent or ambiguous',r
if os.environ.get('GSE_FORCE_FAILURE'):assert r.hardware_admitted
report={'status':'BOUNDED_ELF_SLOT_LAYOUT_PASS','controls':count,'positive_result':'ELF_LAYOUT_ONLY','retained_missing_slot_refused':True,'retained_sha256':binding['sha256'],'static_reservation_validated':False,'hardware_admitted':False,'recovery_admitted':False,'limits':['Synthetic ELF fixtures; no deployment or address selection','ELF layout only; ownership/MMU/cache/live visibility remain unqualified']}
(out/'layout-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
