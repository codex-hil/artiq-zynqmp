/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Linux-user test helper only. Syscalls write/exit; no MMIO or IRQ code. */
#include "gic_mock_a53_support.h"
__attribute__((noinline)) void gic_test_check(int condition) {
 if(!condition) {
  register long x0 __asm__("x0")=99;
  register long x8 __asm__("x8")=93;
  __asm__ volatile("svc #0"::"r"(x0),"r"(x8):"memory");
  __builtin_unreachable();
 }
}
void *memset(void *destination,int value,size_t count) {
 /* Maximum helper request in this fixed mock harness, not a general libc. */
 gic_test_check(count<=5272);
 volatile unsigned char *p=destination;
 for(size_t i=0;i<count;i++)p[i]=(unsigned char)value;
 return destination;
}
int memcmp(const void *left,const void *right,size_t count) {
 gic_test_check(count<=5272);
 const unsigned char *a=left,*b=right;
 for(size_t i=0;i<count;i++)if(a[i]!=b[i])return a[i]<b[i]?-1:1;
 return 0;
}
void gic_test_pass(unsigned checks) {
#ifdef GOC_ENABLE_MOCK_ONLY
 gic_test_check(checks==43360);
#else
 gic_test_check(checks==1);
#endif
 static const char message[]="GIC_CURSOR_A53_MOCK_PASS\n";
 register long x0 __asm__("x0")=1;
 register const char *x1 __asm__("x1")=message;
 register long x2 __asm__("x2")=sizeof(message)-1;
 register long x8 __asm__("x8")=64;
 __asm__ volatile("svc #0"::"r"(x0),"r"(x1),"r"(x2),"r"(x8):"memory");
}
__asm__(".global _start\n_start:\nbl main\nmov x8, #93\nsvc #0\n");
