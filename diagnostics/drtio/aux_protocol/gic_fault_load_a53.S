/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* COMPILE-ONLY specimen. Never linked into retained firmware or executed. */
#if defined(GFL_ENABLE_COMPILE_ONLY) && GFL_ENABLE_COMPILE_ONLY
.section .text.gfl_probe,"ax",%progbits
.balign 4
.global gfl_typer_probe
.global gfl_load_pc
.global gfl_recovery_pc
.global gfl_probe_end
.type gfl_typer_probe,%function
gfl_typer_probe:
 mov x2, x0                 /* keep caller's private RAM output pointer */
 movz x1, #4
 movk x1, #0xf901, lsl #16   /* fixed RO TYPER address, no arbitrary input */
gfl_load_pc:
 ldr w0, [x1]               /* exact 0xb9400020 fixture; only recoverable PC candidate */
 str w0, [x2]               /* success only; a store fault is NOT covered */
 mov w0, #0
 ret
gfl_recovery_pc:
 mov w0, #2                 /* failure; no output store or retry */
 ret
gfl_probe_end:
.size gfl_typer_probe, .-gfl_typer_probe
#endif
.section .note.GNU-stack,"",%progbits
