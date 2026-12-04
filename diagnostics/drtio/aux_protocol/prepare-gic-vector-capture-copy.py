#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Create new hash-bound source copies only; never edit/execute retained vectors."""
import argparse,hashlib,json,pathlib,tarfile,io,difflib
p=argparse.ArgumentParser();p.add_argument('--retained',type=pathlib.Path,required=True);p.add_argument('--output',type=pathlib.Path,required=True);a=p.parse_args();b=a.retained/'bsp'
source=b/'libsrc/standalone/src/arm/ARMv8/64bit/gcc/asm_vectors.S';obj=b/'libsrc/build_configs/gen_bsp/libsrc/standalone/src/CMakeFiles/xilstandalone.dir/arm/ARMv8/64bit/gcc/asm_vectors.S.obj'
raw=source.read_bytes();old_obj=obj.read_bytes();sha=lambda value:hashlib.sha256(value).hexdigest()
assert sha(raw)=='077d75537b9acd54e8a0691868e24641e59f1d7979dc603290b16bbb2346c5ba'
assert sha(old_obj)=='7f45a28466a4056ccab44d81dfdb4b10e9ba2b271f25bfd4d0b49483c573309c'
text=raw.decode();site='synchronoushandler:\n\tbl\tSynchronousInterrupt\n';assert text.count(site)==1 and text.count('\n.end\n')==1
switch='#if defined(GFC_ENABLE_COPY_ONLY_CAPTURE) && GFC_ENABLE_COPY_ONLY_CAPTURE\n'
modified=text.replace(site,'synchronoushandler:\n'+switch+'\tbl\tgfc_copy_capture_wrapper\n#else\n\tbl\tSynchronousInterrupt\n#endif\n')
wrapper='''/* Copy-only capture ABI additions: SPDX-License-Identifier: MIT */
.if (EL3 != 1)
.error "copy-only capture requires EL3"
.endif
.pushsection .text.gfc_capture_wrapper,"ax",%progbits
.balign 4
.global gfc_copy_capture_wrapper
.type gfc_copy_capture_wrapper,%function
gfc_copy_capture_wrapper:
 stp x29, x30, [sp,#-16]!
 add x0, sp, #16
 mrs x1, ELR_EL3
 mrs x2, SPSR_EL3
 mrs x3, ESR_EL3
 mrs x4, FAR_EL3
 mrs x5, MPIDR_EL1
 mrs x6, CurrentEL
 mrs x7, DAIF
 bl gfc_copy_capture_unbound
 ldp x29, x30, [sp],#16
 b SynchronousInterrupt
.size gfc_copy_capture_wrapper, .-gfc_copy_capture_wrapper
.popsection
'''
modified=modified.replace('\n.end\n','\n'+switch+wrapper+'#endif\n.end\n')
data={'original/asm_vectors.S':raw,'copy/asm_vectors.S':modified.encode(),'retained-vectors.o':old_obj,'Xilinx.spec':(b/'Xilinx.spec').read_bytes()}
for name in ('bspconfig.h','xmem_config.h','xparameters_ps.h'):
 for prefix,folder in [('gen-include','libsrc/build_configs/gen_bsp/include'),('bsp-include','include')]:data[prefix+'/'+name]=(b/folder/name).read_bytes()
commands=json.loads((b/'libsrc/compile_commands.json').read_text());row=next(r for r in commands if r['file']==str(source));data['retained-command.json']=(json.dumps(row,indent=2)+'\n').encode()
a.output.mkdir(parents=True,exist_ok=False)
for name,value in data.items():
 target=a.output/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(value)
manifest={name:sha(value) for name,value in data.items()};(a.output/'bundle-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
with tarfile.open(a.output/'inputs.tar.gz','w:gz') as archive:
 for name,value in data.items():
  member=tarfile.TarInfo(name);member.size=len(value);archive.addfile(member,io.BytesIO(value))
(a.output/'capture.patch').write_text(''.join(difflib.unified_diff(text.splitlines(True),modified.splitlines(True),fromfile='retained/asm_vectors.S',tofile='copy-only/asm_vectors.S')))
report={'status':'COPY_ONLY_DEFAULT_OFF_UNBOUND_CAPTURE_PREPARED','retained_source_sha256':sha(raw),'retained_object_sha256':sha(old_obj),'copy_source_sha256':sha(modified.encode()),'bundle_files':manifest,'hardware_accessed':False,'retained_modified':False,'handler_installed':False,'runtime_admitted':False,'limits':['Source-copy only; no compile/execute/handler/link admission yet','Enabled wrapper unresolved hook, no ELR/SPSR or GIC writes','Extra wrapper16B frame, banked values raw and unauthenticated']}
(a.output/'preparation.json').write_text(json.dumps(report,indent=2)+'\n')
assert source.read_bytes()==raw and obj.read_bytes()==old_obj;print(report['status'])
