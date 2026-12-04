#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read retained files only; never execute the ELF or access a board."""
import argparse,hashlib,json,pathlib,struct,subprocess
p=argparse.ArgumentParser();p.add_argument('--retained',type=pathlib.Path,required=True);p.add_argument('--objdump',type=pathlib.Path,required=True);p.add_argument('--output',type=pathlib.Path,required=True);a=p.parse_args()
elf=a.retained/'app/build/lwip_echo_server.elf';raw=elf.read_bytes();digest=hashlib.sha256(raw).hexdigest()
assert digest=='29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3','retained ELF identity changed'
assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)]
def read(address,count):
 matches=[r for r in rows if r[1]!=8 and r[3]<=address and address+count<=r[3]+r[5] and r[2]&2]
 assert len(matches)==1,hex(address)
 r=matches[0];return raw[r[4]+address-r[3]:r[4]+address-r[3]+count]
def u64(address):return struct.unpack('<Q',read(address,8))[0]
def u32(address):return struct.unpack('<I',read(address,4))[0]
symtext=subprocess.check_output(['readelf','-sW',str(elf)],text=True)
symbols={f[-1]:int(f[1],16) for line in symtext.splitlines() if len(f:=line.split())>=8 and f[0][:-1].isdigit() and f[0].endswith(':') and f[6]!='UND'}
walks={}
for address in (0xf9010000,0xf9020000):
 base=symbols['MMUTableL0'];walk=[]
 for shift in (39,30,21):
  index=(address>>shift)&511;entry=base+8*index;desc=u64(entry);walk.append({'shift':shift,'table':hex(base),'index':index,'entry':hex(entry),'descriptor':hex(desc)})
  assert desc&3==(1 if shift==21 else 3)
  base=desc&0x0000fffffffff000
 assert desc==0x600000f9000409
 walks[hex(address)]={'walk':walk,'identity_block_base':'0xf9000000','block_bytes':0x200000,'attribute_index':(desc>>2)&7,'nonsecure_descriptor_bit':(desc>>5)&1,'pxn':(desc>>53)&1,'uxn':(desc>>54)&1}
assert u64(0xb78)==symbols['MMUTableL0'] and u64(0xb80)==0x000000bb0400ff44
assert u32(symbols['InitEL1'])==0x14000001 and symbols['error']==symbols['InitEL1']+4 and u32(symbols['error'])==0x14000000
handler=symbols['Xil_SyncErrorHandler'];assert u64(symbols['XExc_VectorTable']+16)==handler
assert u32(handler)==0xd503201f and u32(handler+4)==0x14000000
assert u32(symbols['Xil_SErrorHandler'])==0x14000000
stack=symbols['__el3_stack']-symbols['_el3_stack_end'];assert stack==0xa000
snippets={}
for label,lo,hi in [('boot',0x9b4,0xac0),('sync-vector',0x384,0x498),('exception-dispatch',0x5440,0x54b0)]:
 snippets[label]=subprocess.check_output([str(a.objdump),'-d','--start-address='+hex(lo),'--stop-address='+hex(hi),str(elf)],text=True)
assert 'esr_el3' in snippets['sync-vector'] and 'SynchronousInterrupt' in snippets['sync-vector']
b=a.retained/'bsp/libsrc/standalone/src'
paths=[a.retained/'app/src/main.c',a.retained/'app/src/platform_zynqmp.c',a.retained/'app/src/lscript.ld',a.retained/'bsp/include/xparameters.h',b/'arm/ARMv8/64bit/platform/ZynqMP/gcc/translation_table.S',b/'arm/ARMv8/64bit/gcc/boot.S',b/'arm/ARMv8/64bit/gcc/asm_vectors.S',b/'arm/common/xil_exception.c',b/'arm/common/vectors.c']
source_hashes={str(path.relative_to(a.retained)):hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
assert source_hashes['app/src/main.c']=='a8bc1f8eaf6b058cc5556957f1f0618cfd39ec46b56f72aa74309a8a329b86b6'
report={'status':'RETAINED_FILE_REVIEW_COMPLETE_LIVE_CALLBACK_NOT_ADMITTED','retained_elf':str(elf),'retained_elf_sha256':digest,'source_sha256':source_hashes,'gic_static_walks':walks,'boot_ttbr0_el3_literal':hex(u64(0xb78)),'boot_mair_el3_literal':hex(u64(0xb80)),'boot_el1_entry':'branches to error self-loop; linked startup configured for EL3','sync_handler_pointer':hex(handler),'sync_handler_loop_pc':hex(handler+4),'serror_handler_loop_pc':hex(symbols['Xil_SErrorHandler']),'el3_stack_bytes':stack,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'findings':['ELF static tables cover both GIC bases in one 2MiB identity Device block, AttrIndx2; MAIR byte2 zero','Linked sync vector reads ESR_EL3, dispatches through table slot1 to a nonreturning default handler for non-FPU exceptions','A raw failing load cannot become the RAM callback error code under this unchanged handler','No finite completion time for a stalled device load is established by mapping or callback-count limits','ELF startup/security configuration is not proof of currently loaded image/current EL/DAIF or transaction provenance','EL3 stack reservation is not runtime headroom or IRQ/FPU nesting proof'],'next_safe_offline':'Specify and model a narrowly scoped synchronous-fault recovery admission predicate using exact load PC, fault kind/address and active observation state; unrelated exceptions must retain prior behavior. This is a RAM-only design step, not authorization to install a handler or issue MMIO.'}
a.output.mkdir(parents=True,exist_ok=False)
for name,text in snippets.items():(a.output/(name+'.dis')).write_text(text)
(a.output/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(report['status'])
