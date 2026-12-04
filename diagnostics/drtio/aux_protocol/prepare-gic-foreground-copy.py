#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Prepare a hash-gated NEW copy with a default-off, unbound foreground hook."""
import argparse,difflib,hashlib,json,shlex,shutil
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--retained',type=Path,required=True);p.add_argument('--expected-main-sha256',required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--remote-root',required=True);a=p.parse_args()
source=a.retained/'app/src/main.c';raw=source.read_bytes();sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert hashlib.sha256(raw).hexdigest()==a.expected_main_sha256,'retained main changed'
obj=a.retained/'app/build/CMakeFiles/lwip_echo_server.elf.dir/main.c.obj';objsha=sha(obj)
text=raw.decode();decl='extern void genesys_kernel_poll(void);\n';site='        genesys_kernel_poll();\n'
assert text.count(decl)==text.count(site)==1
switch='#if defined(GOC_ENABLE_COPY_ONLY_FOREGROUND_HOOK) && GOC_ENABLE_COPY_ONLY_FOREGROUND_HOOK\n'
modified=text.replace(decl,decl+switch+'extern void goc_copy_only_foreground_noop(void);\n#endif\n').replace(site,site+switch+'        goc_copy_only_foreground_noop();\n#endif\n')
a.output.mkdir(parents=True,exist_ok=False)
for sub in ('app/src','app/build/include','bsp/include'):
 shutil.copytree(a.retained/sub,a.output/'input'/sub)
shutil.copyfile(a.retained/'bsp/Xilinx.spec',a.output/'input/bsp/Xilinx.spec')
(a.output/'input/app/src/main.c').write_text(modified);(a.output/'original-main.c').write_bytes(raw);shutil.copyfile(obj,a.output/'retained-main.o')
(a.output/'hook.patch').write_text(''.join(difflib.unified_diff(text.splitlines(True),modified.splitlines(True),fromfile='retained/main.c',tofile='copy-only/main.c')))
rows=json.loads((a.retained/'app/build/compile_commands.json').read_text());row=next(r for r in rows if Path(r['file']).name=='main.c');command=shlex.split(row['command'])
oldtool='/srv/codex-hil-data/artiq-zynqmp/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf'
newtool='/srv/nvme-fast-2/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf'
command=[arg.replace(str(a.retained),a.remote_root+'/input').replace(oldtool,newtool) for arg in command]
commands=[];lines=['#!/bin/bash','set -euo pipefail','cd '+shlex.quote(a.remote_root)]
for mode,flags in (('default-off',[]),('enabled-unbound',['-DGOC_ENABLE_COPY_ONLY_FOREGROUND_HOOK=1'])):
 cmd=command.copy();cmd[cmd.index('-o')+1]=a.remote_root+'/'+mode+'.o';cmd+=['-fstack-usage',*flags];commands.append(cmd);lines.append(shlex.join(cmd))
 prefix=newtool+'/bin/aarch64-none-elf'
 lines.append(shlex.join([prefix+'-objdump','-dr',mode+'.o'])+' > '+mode+'.dis')
 lines.append(shlex.join([prefix+'-nm','-u',mode+'.o'])+' > '+mode+'.undefined')
 lines.append(shlex.join([prefix+'-nm','-S',mode+'.o'])+' > '+mode+'.nm')
(a.output/'commands.json').write_text(json.dumps(commands,indent=2)+'\n');(a.output/'build.sh').write_text('\n'.join(lines)+'\n')
receipt={'status':'COPY_ONLY_DEFAULT_OFF_UNBOUND_HOOK_PREPARED','retained_main':str(source),'retained_main_sha256':sha(source),'copy_main_sha256':sha(a.output/'input/app/src/main.c'),'retained_object_sha256':objsha,'source_alias_retained':str(source),'source_alias_copy':a.remote_root+'/input/app/src/main.c','hardware_accessed':False,'retained_modified':False,'runtime_admitted':False,'limits':['Only copied main source changed; original retained main/object checked unchanged','Enabled symbol is deliberately undefined: no cursor/backend definition or runnable image','No optimization/ABI flags changed from retained compile database; paths remapped only']}
(a.output/'preparation.json').write_text(json.dumps(receipt,indent=2)+'\n')
assert source.read_bytes()==raw and sha(obj)==objsha;print(receipt['status'])
