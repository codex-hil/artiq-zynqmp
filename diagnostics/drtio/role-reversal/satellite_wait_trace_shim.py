#!/usr/bin/python3
# SPDX-License-Identifier: LGPL-3.0-or-later
import os,pathlib
root=pathlib.Path.cwd();out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
args=['/lib64/ld-linux-x86-64.so.2','--library-path',str(root/'trace-libs'),str(root/'strace'),'-f','-ttt','-T','-e','trace=futex,wait4,waitid,nanosleep,clock_nanosleep','-o',str(out/'wait-syscalls.log'),'--',os.environ['TRACE_REAL_VIVADO'],*__import__('sys').argv[1:]]
os.execv(args[0],args)
