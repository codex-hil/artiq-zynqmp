/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Linux-user stdin/stdout/exit and RAM helpers ONLY. No firmware/board ABI. */
#include "gic_frame_proposal_a53_support.h"
static long call3(long number,long a,long b,long c) {
 register long x0 __asm__("x0")=a;register long x1 __asm__("x1")=b;
 register long x2 __asm__("x2")=c;register long x8 __asm__("x8")=number;
 __asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x2),"r"(x8):"memory","cc");return x0;
}
__attribute__((noinline)) void gfp_test_check(int ok) {if(!ok){call3(93,99,0,0);__builtin_unreachable();}}
void *memset(void *out,int value,size_t count) {
 assert(count<=1024);volatile unsigned char *p=out;
 for(size_t i=0;i<count;i++)p[i]=(unsigned char)value;
 return out;
}
void *memcpy(void *out,const void *in,size_t count) {
 assert(count<=1024);volatile unsigned char *p=out;const volatile unsigned char *q=in;
 for(size_t i=0;i<count;i++)p[i]=q[i];
 return out;
}
int memcmp(const void *a,const void *b,size_t count) {
 assert(count<=1024);const unsigned char *p=a,*q=b;
 for(size_t i=0;i<count;i++)if(p[i]!=q[i])return p[i]<q[i]?-1:1;
 return 0;
}
int gfp_test_read(void *out,size_t count) {
 assert(count&&count<=1024);size_t got=0;
 while(got<count){long n=call3(63,0,(long)((unsigned char*)out+got),(long)(count-got));if(n==0){assert(!got);return 0;}assert(n>0&&(unsigned long)n<=count-got);got+=(size_t)n;}
 return 1;
}
void gfp_test_emit(uint64_t first,uint64_t second) {
 uint64_t words[]={first,second};assert(call3(64,1,(long)words,sizeof words)==sizeof words);
}
void gfp_test_done(unsigned count) {assert(count&&count<20000);gfp_test_emit(UINT64_MAX,count);}
__asm__(".global _start\n_start:\nbl main\nmov x8,#93\nsvc #0\n");
