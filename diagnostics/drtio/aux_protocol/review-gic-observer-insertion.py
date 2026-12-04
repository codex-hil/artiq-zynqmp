#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-3.0-or-later
"""Read retained source only: lexical insertion-point inventory, not C proof."""
import argparse,hashlib,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--retained',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
repo=Path(__file__).resolve().parents[3];retained=a.retained
bindings=[]
def read(path):
 raw=path.read_bytes();bindings.append({'path':str(path),'sha256':hashlib.sha256(raw).hexdigest()});return raw.decode()
def line(text,anchor):
 assert text.count(anchor)==1,('missing/ambiguous source anchor',anchor)
 return text[:text.index(anchor)].count('\n')+1
main=read(retained/'app/src/main.c');platform=read(retained/'app/src/platform.c')
mgmt=read(retained/'app/src/management_lwip.c');kernel=read(retained/'app/src/kernel_lwip.c');debug=read(retained/'app/src/debug_lwip.c')
loop_start=line(main,'\twhile (1) {')
order=['tcp_fasttmr();','tcp_slowtmr();','xemacif_input(echo_netif);','transfer_data();','genesys_kernel_poll();']
# xemacif_input also appears in DHCP startup; restrict anchors to final loop.
loop=main.split('\twhile (1) {',1)[1].split('/* never reached */',1)[0]
positions=[line(loop,item) for item in order];assert positions==sorted(positions)
loop_lines={anchor:loop_start+line(loop,anchor) for anchor in order}
assert 'TimerCounterHandler' in platform and 'timer_callback();' in platform
assert 'TcpFastTmrFlag = 1' in platform and 'TcpSlowTmrFlag = 1' in platform
assert 'void genesys_kernel_poll(void)' in kernel and 'Xil_DCacheInvalidateRange' in kernel
assert 'int genesys_kernel_running(void)' in kernel and 'busy != 0 || dead || recovering' in kernel
assert 'Call Rust exclusively from the single-core foreground lwIP callback loop' in mgmt
comparisons=[]
for name,text in (('management_lwip.c',mgmt),('kernel_lwip.c',kernel),('debug_lwip.c',debug)):
 current=repo/'boards/genesys_zu-5ev/2_firmware_a53/c'/name
 current_text=read(current)
 comparisons.append({'name':name,'same_bytes_as_retained':current_text==text})
elf=retained/'app/build/lwip_echo_server.elf'
bindings.append({'path':str(elf),'sha256':hashlib.sha256(elf.read_bytes()).hexdigest()})
r={'status':'SOURCE_ONLY_INSERTION_REVIEW_COMPLETE_NOT_INTEGRATED','main_loop_lines':loop_lines,'candidate_after_line':loop_lines['genesys_kernel_poll();'],'source_comparisons':comparisons,'bindings':bindings,'decision':'Candidate after existing network/worker service, one bounded cursor operation per eligible turn; never call full synchronous gmo_observe from main loop or network/IRQ callbacks','required_design':['Default-disabled compile path emits no observer code/BSS/calls','Foreground-only single-use cursor; no synchronous 1290-read dump or full-buffer clear per turn','Kernel busy/dead/recovering gates optional work only, never skips network/worker service','No lwIP/RTIO/mailbox calls from observer callback; no reentry, auto-rearm or new network endpoint','Read-count cap is not wall-time control; prove callback timeout before any real backend','Identity/security bank/current runtime and complete stack/IRQ/recovery gates remain open'],'hardware_accessed':False,'runtime_modified':False,'runtime_admitted':False,'limits':['Lexical source anchors, not control-flow or timing proof','Retained file hash does not prove current physical image','Current checkout sources differ; no automatic replacement or ABI transfer']}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n');print(r['status'])
