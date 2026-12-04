/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Linux-user single-view tests only: bounded RAM helper and write/exit syscalls. */
#include "gic_mock_a53_support.h"
__attribute__((noinline)) void gic_test_check(int condition) {
 if(!condition){register long x0 __asm__("x0")=99;register long x8 __asm__("x8")=93;
  __asm__ volatile("svc #0"::"r"(x0),"r"(x8):"memory");__builtin_unreachable();}
}
void *memset(void *destination,int value,size_t count) {
 gic_test_check(count<=64); /* Adapter never clears full staging synchronously. */
 volatile unsigned char *p=destination;
 for(size_t i=0;i<count;i++)p[i]=(unsigned char)value;
 return destination;
}
void gic_test_pass(unsigned scenario) {
 gic_test_check(scenario<10);
 static const char message[]="GIC_SINGLE_VIEW_RAM_A53_PASS\n";
 register long x0 __asm__("x0")=1;register const char *x1 __asm__("x1")=message;
 register long x2 __asm__("x2")=sizeof(message)-1;register long x8 __asm__("x8")=64;
 __asm__ volatile("svc #0"::"r"(x0),"r"(x1),"r"(x2),"r"(x8):"memory");
}
__asm__(".global _start\n_start:\nldr x0, [sp]\nadd x1, sp, #8\nbl main\nmov x8, #93\nsvc #0\n");
