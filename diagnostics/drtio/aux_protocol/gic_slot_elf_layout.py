# SPDX-License-Identifier: LGPL-3.0-or-later
"""Bounded file-only ELF slot layout check. No address selection or I/O."""
from dataclasses import dataclass
import hashlib
import struct
MAX=(1<<64)-1
@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    slot: tuple[int,int] | None = None
    section: tuple[int,int] | None = None
    static_reservation_validated: bool = False
    hardware_admitted: bool = False
    recovery_admitted: bool = False
    section_type: int | None = None
    section_flags: int | None = None
    neighbors: tuple[tuple[str,int,int], ...] = ()
class Invalid(Exception):pass
class Refuse(Exception):pass

def need(ok,reason):
    if not ok:raise Invalid(reason)
def admit(ok,reason):
    if not ok:raise Refuse(reason)
def end(a,n):
    need(type(a) is int and type(n) is int and 0<=a<=MAX and 0<=n<=MAX-a,'extent overflow/type')
    return a+n

def inspect(image,expected_sha256,symbol,section,address):
    try:
        need(type(image) is bytes and 64<=len(image)<=64*1024*1024,'image size/type')
        need(type(expected_sha256) is str and len(expected_sha256)==64 and all(c in '0123456789abcdef' for c in expected_sha256),'hash format')
        admit(hashlib.sha256(image).hexdigest()==expected_sha256,'image hash mismatch')
        for name in (symbol,section):need(type(name) is str and 0<len(name)<=256 and name.isascii() and '\0' not in name,'query name')
        need(type(address) is int and 0<=address<=MAX and address%8==0,'query address')
        slot_end=end(address,344)
        need(image[:7]==b'\x7fELF\x02\x01\x01','ELF64 little-endian v1 required')
        h=struct.unpack_from('<HHIQQQIHHHHHH',image,16)
        typ,machine,version,entry,po,so,flags,eh,pe,pn,se,sn,si=h
        need(typ==2 and machine==183 and version==1 and eh==64,'AArch64 executable required')
        need(pe==56 and 1<=pn<=64 and se==64 and 1<=sn<=4096 and 0<si<sn,'table counts/entry sizes')
        def block(offset,n):
            limit=end(offset,n);need(limit<=len(image),'file extent');return image[offset:limit]
        block(po,pn*pe);block(so,sn*se)
        rows=[struct.unpack_from('<IIQQQQIIQQ',image,so+i*se) for i in range(sn)]
        need(rows[0]==(0,)*10,'null section')
        for row in rows:
            name,t,f,a,o,n,link,info,align,entsize=row
            end(a,n);need(align==0 or align&(align-1)==0,'section alignment')
            if t!=8:block(o,n)
        need(rows[si][1]==3 and rows[si][5]<=8*1024*1024,'section string table')
        strings=block(rows[si][4],rows[si][5])
        def string(data,offset):
            need(offset<len(data),'string offset');last=data.find(b'\0',offset);need(last>=offset and last-offset<=4096,'unterminated/long string')
            try:return data[offset:last].decode('ascii')
            except UnicodeDecodeError:raise Invalid('non-ASCII string')
        names=[string(strings,row[0]) for row in rows]
        programs=[struct.unpack_from('<IIQQQQQQ',image,po+i*pe) for i in range(pn)]
        for t,f,o,va,pa,fs,ms,align in programs:
            need(fs<=ms,'segment filesz > memsz');end(va,ms);end(pa,ms);block(o,fs)
            need(align in (0,1) or align&(align-1)==0,'segment alignment')
            if align>1:need(va%align==o%align,'segment offset alignment')
        matches=[];objects=[]
        for idx,row in enumerate(rows):
            if row[1]!=2:continue
            need(row[9]==24 and row[5]%24==0 and row[5]//24<=262144 and 0<row[6]<sn and rows[row[6]][1]==3,'symbol table descriptor')
            st=block(rows[row[6]][4],rows[row[6]][5]);need(len(st)<=8*1024*1024,'symbol strings size')
            for i in range(row[5]//24):
                no,info,other,sh,value,n=struct.unpack_from('<IBBHQQ',image,row[4]+24*i)
                name=string(st,no);end(value,n)
                if name==symbol:matches.append((info,other,sh,value,n))
                if (info&15)==1 and 0<sh<sn and rows[sh][2]&2 and n:objects.append((name,sh,value,n))
        admit(len(matches)==1,'slot symbol absent or ambiguous')
        info,other,sh,value,n=matches[0]
        admit(info==0x11 and other==0 and 0<sh<sn,'global object symbol required')
        admit(value==address and n==344,'slot address/size mismatch')
        row=rows[sh];sa,snbytes=row[3],row[5];section_end=end(sa,snbytes)
        admit(names[sh]==section and names.count(section)==1,'section name absent or ambiguous')
        admit(row[1] in (1,8) and row[2]==3 and row[8]>=8 and sa%row[8]==0,'writable alloc section required')
        admit(sa<=address<slot_end<=section_end,'symbol outside section')
        for idx,other_row in enumerate(rows):
            if idx!=sh and other_row[2]&2 and other_row[5]:
                oa,oe=other_row[3],end(other_row[3],other_row[5]);admit(not(address<oe and oa<slot_end),'other allocated section overlaps slot')
        for name,osh,va,n in objects:
            if name==symbol:continue
            admit(not(address<end(va,n) and va<slot_end),'other object overlaps slot')
        covering=[]
        for t,f,o,va,pa,fs,ms,align in programs:
            if t==1 and va<=address and slot_end<=end(va,ms):
                admit(f==6 and va==pa,'slot load must be read/write, non-executable and identity-addressed')
                if row[1]==1:
                    admit(slot_end<=end(va,fs) and row[4]+address-sa==o+address-va,'slot file/load mapping mismatch')
                covering.append((va,ms))
        admit(len(covering)==1,'unique writable load coverage required')
        neighbors=[('section:'+names[i],x[3],end(x[3],x[5])) for i,x in enumerate(rows) if i!=sh and x[2]&2 and x[5]]
        neighbors += [('object:'+name,va,end(va,n)) for name,osh,va,n in objects if name!=symbol]
        return Result('ELF_LAYOUT_ONLY','Static ownership, exclusion completeness, mapping/cache semantics and live visibility remain unverified',(address,slot_end),(sa,section_end),section_type=row[1],section_flags=row[2],neighbors=tuple(neighbors))
    except Invalid as exc:return Result('INVALID_INPUT',str(exc))
    except Refuse as exc:return Result('LAYOUT_REFUSED',str(exc))
