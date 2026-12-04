/* SPDX-License-Identifier: MIT */
/* Synthetic caller/hook only. No production capture symbol or EL3 read. */
.text
.balign 4
.global gct_exercise
.type gct_exercise,%function
gct_exercise:
 stp x19,x20,[sp,#-16]!
 stp x21,x22,[sp,#-16]!
 stp x23,x24,[sp,#-16]!
 stp x25,x26,[sp,#-16]!
 stp x27,x28,[sp,#-16]!
 stp x29,x30,[sp,#-16]!
 sub sp,sp,#176
 adrp x9,gct_expected_area
 add x9,x9,:lo12:gct_expected_area
 mov x10,sp
 str x10,[x9]
 adrp x9,gct_seed
 add x9,x9,:lo12:gct_seed
 str x0,[x9]
 mov x11,#0
1:
 eor x12,x0,x11
 str x12,[x10,x11,lsl #3]
 add x11,x11,#1
 cmp x11,#22
 b.ne 1b
 mov x19,#0x1919
 mov x20,#0x2020
 mov x21,#0x2121
 mov x22,#0x2222
 mov x23,#0x2323
 mov x24,#0x2424
 mov x25,#0x2525
 mov x26,#0x2626
 mov x27,#0x2727
 mov x28,#0x2828
 mov x29,#0x2929
 bl gct_synthetic_wrapper
.global gct_return
gct_return:
 adrp x9,gct_expected_area
 add x9,x9,:lo12:gct_expected_area
 ldr x10,[x9]
 mov x11,sp
 cmp x10,x11
 b.ne gct_fail
 mov x9,#0x1919
 cmp x19,x9
 b.ne gct_fail
 mov x9,#0x2020
 cmp x20,x9
 b.ne gct_fail
 mov x9,#0x2121
 cmp x21,x9
 b.ne gct_fail
 mov x9,#0x2222
 cmp x22,x9
 b.ne gct_fail
 mov x9,#0x2323
 cmp x23,x9
 b.ne gct_fail
 mov x9,#0x2424
 cmp x24,x9
 b.ne gct_fail
 mov x9,#0x2525
 cmp x25,x9
 b.ne gct_fail
 mov x9,#0x2626
 cmp x26,x9
 b.ne gct_fail
 mov x9,#0x2727
 cmp x27,x9
 b.ne gct_fail
 mov x9,#0x2828
 cmp x28,x9
 b.ne gct_fail
 mov x9,#0x2929
 cmp x29,x9
 b.ne gct_fail
 adrp x9,gct_seed
 add x9,x9,:lo12:gct_seed
 ldr x0,[x9]
 mov x11,#0
2:
 eor x12,x0,x11
 ldr x13,[x10,x11,lsl #3]
 cmp x12,x13
 b.ne gct_fail
 add x11,x11,#1
 cmp x11,#22
 b.ne 2b
 add sp,sp,#176
 ldp x29,x30,[sp],#16
 ldp x27,x28,[sp],#16
 ldp x25,x26,[sp],#16
 ldp x23,x24,[sp],#16
 ldp x21,x22,[sp],#16
 ldp x19,x20,[sp],#16
 mov x0,#0
 ret
.size gct_exercise,.-gct_exercise
.global gct_synthetic_capture
.type gct_synthetic_capture,%function
gct_synthetic_capture:
 stp x29,x30,[sp,#-16]!
 bl gct_validate_args
 ldp x29,x30,[sp],#16
 ret
.size gct_synthetic_capture,.-gct_synthetic_capture
.global gct_fail
.type gct_fail,%function
gct_fail:
 mov x0,#99
 mov x8,#93
 svc #0
.size gct_fail,.-gct_fail
.global _start
_start:
 bl main
 mov x8,#93
 svc #0
.section .note.GNU-stack,"",%progbits
