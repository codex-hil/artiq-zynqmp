/* SPDX-License-Identifier: MIT */
.section .text.gct_synthetic_wrapper,"ax",%progbits
.balign 4
.global gct_synthetic_wrapper
.type gct_synthetic_wrapper,%function
gct_synthetic_wrapper:
 stp x29, x30, [sp,#-16]!
 add x0, sp, #16
 ldr x1, gct_values+0
 ldr x2, gct_values+8
 ldr x3, gct_values+16
 ldr x4, gct_values+24
 ldr x5, gct_values+32
 ldr x6, gct_values+40
 ldr x7, gct_values+48
 bl gct_synthetic_capture
 ldp x29, x30, [sp],#16
 b gct_synthetic_prior
.size gct_synthetic_wrapper,.-gct_synthetic_wrapper
.section .rodata.gct_values,"a",%progbits
.balign 8
gct_values:
 .quad 0x1000c
 .quad 0x3cd
 .quad 0x96000010
 .quad 0xf9010004
 .quad 0x80000000
 .quad 0xc
 .quad 0x3c0
.section .note.GNU-stack,"",%progbits
