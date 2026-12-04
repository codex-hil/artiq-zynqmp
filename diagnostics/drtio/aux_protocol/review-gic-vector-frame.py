#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read retained ELF/vector files only; no code or hardware execution."""
import argparse,hashlib,json,pathlib,re,struct,subprocess
p=argparse.ArgumentParser();p.add_argument('--retained',type=pathlib.Path,required=True);p.add_argument('--objdump',type=pathlib.Path,required=True);p.add_argument('--output',type=pathlib.Path,required=True);a=p.parse_args()
elf=a.retained/'app/build/lwip_echo_server.elf';raw=elf.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3'
assert raw[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',raw,18)[0]==183
shoff=struct.unpack_from('<Q',raw,40)[0];size,count,names=struct.unpack_from('<HHH',raw,58)
rows=[struct.unpack_from('<IIQQQQIIQQ',raw,shoff+i*size) for i in range(count)]
def read(addr,n):
 matches=[r for r in rows if r[1]!=8 and r[2]&2 and r[3]<=addr and addr+n<=r[3]+r[5]];assert len(matches)==1
 r=matches[0];return raw[r[4]+addr-r[3]:r[4]+addr-r[3]+n]
def word(addr):return struct.unpack('<I',read(addr,4))[0]
symtext=subprocess.check_output(['readelf','-sW',str(elf)],text=True)
symbols={f[-1]:int(f[1],16) for line in symtext.splitlines() if len(f:=line.split())>=8 and f[0][:-1].isdigit() and f[6]!='UND'}
pairs=[(n,n+1) for n in range(0,20,2)]+[(29,30)]
entry=symbols['SynchronousInterruptHandler'];restore=symbols['restorecontext'];call=symbols['synchronoushandler'];assert entry==0x384 and restore==0x458 and call==0x454
for i,(first,second) in enumerate(pairs):assert word(entry+4*i)==0xa9bf0000+(second<<10)+(31<<5)+first
slots={}
for i,(first,second) in enumerate(reversed(pairs)):
 assert word(restore+4*i)==0xa8c10000+(second<<10)+(31<<5)+first
 slots['x'+str(first)]=i*16;slots['x'+str(second)]=i*16+8
assert word(restore+44)==0xd69f03e0  # ERET after exactly eleven pops.
assert slots['x0']==160 and slots['x1']==168 and slots['x2']==144 and slots['x30']==8
branch=word(call);assert branch&0xfc000000==0x94000000
imm=branch&0x3ffffff;imm=imm-(1<<26) if imm&(1<<25) else imm
assert call+4*imm==symbols['SynchronousInterrupt']
# Dispatch table slot1 passes handler data (NULL in this ELF), not a stack pointer.
dispatch=symbols['SynchronousInterrupt'];assert read(dispatch,20)==bytes.fromhex('a00200d000201491010041a9f00301aa00021fd6')
table=symbols['XExc_VectorTable'];handler,data=struct.unpack('<QQ',read(table+16,16));assert handler==symbols['Xil_SyncErrorHandler'] and data==0
irq=symbols['IRQInterruptHandler'];assert irq==0x488
for i,(first,second) in enumerate(pairs):assert word(irq+4*i)==0xa9bf0000+(second<<10)+(31<<5)+first
assert tuple(word(irq+44+4*i) for i in range(5))==(0xd53e1140,0xd53e4021,0xd53e4002,0xa9bf07e0,0xf81f0fe2)
snippets={}
for name,lo,hi in [('sync-save-and-fpu',entry,call),('sync-call-restore',call,irq),('dispatch',dispatch,dispatch+20),('irq-extra-bank-save',irq,irq+64)]:
 snippets[name]=subprocess.check_output([str(a.objdump),'-d','--start-address='+hex(lo),'--stop-address='+hex(hi),str(elf)],text=True)
# The non-FPU sync path consists of the prologue/classifier, call and restore,
# plus C dispatch. Unlike IRQ it has no banked ELR/SPSR spill or reload.
classifier=subprocess.check_output([str(a.objdump),'-d','--start-address='+hex(entry),'--stop-address=0x3c4',str(elf)],text=True)
integer_path=classifier+snippets['sync-call-restore']+snippets['dispatch']
assert not re.search(r'\b(?:elr_el3|spsr_el3)\b',integer_path,re.I)
b=a.retained/'bsp/libsrc/standalone/src';paths=[b/'arm/ARMv8/64bit/gcc/asm_vectors.S',b/'arm/common/vectors.c',b/'arm/common/xil_exception.c']
report={'status':'RETAINED_SYNC_FRAME_FILE_AUDIT_COMPLETE_NO_LIVE_ADMISSION','retained_elf_sha256':sha,'source_sha256':{str(x.relative_to(a.retained)):hashlib.sha256(x.read_bytes()).hexdigest() for x in paths},'sync_entry':hex(entry),'sync_call':hex(call),'sync_restore':hex(restore),'sync_eret':hex(restore+44),'integer_save_bytes':176,'slot_offsets_from_saved_sp':dict(sorted(slots.items(),key=lambda x:x[1])),'registers_not_spilled':['x'+str(i) for i in range(20,29)],'sync_elr_stack_slot':None,'sync_spsr_stack_slot':None,'interrupted_sp_relation':'saved_sp + 176 (same-stack specimen path; not a universal exception-stack selector)','c_dispatch_data':data,'irq_integer_plus_banked_save_bytes':208,'irq_bank_slots_from_irq_saved_sp':{'spsr_el3':0,'padding':8,'cptr_el3':16,'elr_el3':24},'fpu_global_context_bytes_source':528,'hardware_accessed':False,'runtime_admitted':False,'physical_complete':False,'findings':['Virtual full Snapshot cannot be cast to the actual 176-byte sync save area','Synchronous C dispatch receives registered Data=NULL, not saved_sp/ELR/SPSR','Editing an invented RAM ELR slot does not change this unchanged sync exception return','X20-X28 are not captured in sync stack; they require ABI preservation/evidence rather than fabricated slots','Lazy-FPU/IRQ global context and nesting are separate from integer sync model','Default nonreturning handler remains unchanged; no recovery/interface installed'],'next_safe_offline':'Build a read-only RAM frame-view adapter for the audited 176-byte integer layout with explicit separately supplied banked context and code binding. Never fabricate missing registers; return only an unbound continuation proposal and preserve all input bytes. Qualify on S10, no exception installation/MMIO.'}
a.output.mkdir(parents=True,exist_ok=False)
for name,text in snippets.items():(a.output/(name+'.dis')).write_text(text)
(a.output/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(report['status'])
