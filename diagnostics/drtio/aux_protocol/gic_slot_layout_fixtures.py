# SPDX-License-Identifier: LGPL-3.0-or-later
"""Synthetic ELF bytes only; not a target memory reservation."""
import struct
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
