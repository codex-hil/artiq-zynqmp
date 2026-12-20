# SPDX-License-Identifier: LGPL-3.0-or-later
"""Check trace tools and own-child permission only; never attach other processes."""
import ctypes,json,os,pathlib,shutil,signal,subprocess
out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
r={'tools':{n:shutil.which(n) for n in ('strace','gdb','pstack','eu-stack')},'hardware_access':False,'vivado_started':False}
for name in ['ptrace_scope']:
 p=pathlib.Path('/proc/sys/kernel/yama')/name
 r[name]=p.read_text().strip() if p.exists() else None
status=pathlib.Path('/proc/self/status').read_text()
r['security']=[x for x in status.splitlines() if x.startswith(('Seccomp:','Seccomp_filters:','CapEff:','NoNewPrivs:'))]
child=os.fork()
if child==0:
 libc=ctypes.CDLL(None,use_errno=True)
 result=libc.ptrace(0,0,None,None)
 if result==-1: os._exit(min(ctypes.get_errno(),125))
 os.kill(os.getpid(),signal.SIGSTOP)
 os._exit(0)
try:
 pid,st=os.waitpid(child,os.WUNTRACED)
 if os.WIFSTOPPED(st):
  libc=ctypes.CDLL(None,use_errno=True)
  ret=libc.ptrace(7,child,None,None)
  if ret==-1: raise OSError(ctypes.get_errno(),'PTRACE_CONT own child failed')
  _,st=os.waitpid(child,0)
  r['own_child_ptrace']='PASS' if os.WIFEXITED(st) and os.WEXITSTATUS(st)==0 else {'status':st}
 else:r['own_child_ptrace']={'status':st,'exit':os.WEXITSTATUS(st) if os.WIFEXITED(st) else None}
finally:
 try:os.kill(child,signal.SIGKILL)
 except ProcessLookupError:pass
 try:os.waitpid(child,0)
 except ChildProcessError:pass
(out/'trace-tools.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
