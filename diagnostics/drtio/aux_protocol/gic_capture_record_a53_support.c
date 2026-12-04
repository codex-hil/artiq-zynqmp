/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Linux-user test syscalls/RAM helpers; no board or exception-handler code. */
#include "gic_capture_record_a53_support.h"
#include "gic_capture_record_ram.h"
#include <stddef.h>
static unsigned long page_bytes;
const uint32_t gcr_a53_layout[]={sizeof(struct gcr_record),_Alignof(struct gcr_record),sizeof(struct gcr_raw_context),_Alignof(struct gcr_raw_context),offsetof(struct gcr_record,context),offsetof(struct gcr_record,image_sha256),offsetof(struct gcr_record,request_id),offsetof(struct gcr_record,schema),offsetof(struct gcr_record,source_kind),offsetof(struct gcr_record,image_known),offsetof(struct gcr_record,security_view_known),offsetof(struct gcr_record,request_known),offsetof(struct gcr_record,cpu_known),offsetof(struct gcr_record,far_valid_known),offsetof(struct gcr_record,hardware_admitted),offsetof(struct gcr_record,runtime_admitted),offsetof(struct gcr_record,physical_complete),offsetof(struct gcr_record,recovery_performed),offsetof(struct gcr_record,handler_installed),offsetof(struct gcr_raw_context,elr),offsetof(struct gcr_raw_context,spsr),offsetof(struct gcr_raw_context,esr),offsetof(struct gcr_raw_context,far),offsetof(struct gcr_raw_context,mpidr),offsetof(struct gcr_raw_context,current_el_raw),offsetof(struct gcr_raw_context,handler_daif)};
static long call6(long number,long a,long b,long c,long d,long e,long f) {
 register long x0 __asm__("x0")=a;register long x1 __asm__("x1")=b;
 register long x2 __asm__("x2")=c;register long x3 __asm__("x3")=d;
 register long x4 __asm__("x4")=e;register long x5 __asm__("x5")=f;
 register long x8 __asm__("x8")=number;
 __asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x2),"r"(x3),"r"(x4),"r"(x5),"r"(x8):"memory","cc");return x0;
}
__attribute__((noinline)) void gcr_a53_check(int yes) {
 if(!yes){call6(93,99,0,0,0,0,0);__builtin_unreachable();}
}
void *memset(void *out,int value,size_t n) {
 assert(n<=512);volatile unsigned char *p=out;
 for(size_t i=0;i<n;i++)p[i]=(unsigned char)value;
 return out;
}
void *memcpy(void *out,const void *in,size_t n) {
 assert(n<=512);volatile unsigned char *p=out;const volatile unsigned char *q=in;
 for(size_t i=0;i<n;i++)p[i]=q[i];
 return out;
}
int memcmp(const void *a,const void *b,size_t n) {
 assert(n<=512);const unsigned char *p=a,*q=b;
 for(size_t i=0;i<n;i++)if(p[i]!=q[i])return p[i]<q[i]?-1:1;
 return 0;
}
void *mmap(void *address,size_t n,int prot,int flags,int fd,long offset) {
 long result=call6(222,(long)address,(long)n,prot,flags,fd,offset);
 return result<0&&result>=-4095?MAP_FAILED:(void*)result;
}
int mprotect(void *address,size_t n,int prot) {return (int)call6(226,(long)address,(long)n,prot,0,0,0);}
int munmap(void *address,size_t n) {return (int)call6(215,(long)address,(long)n,0,0,0,0);}
void *malloc(size_t n) {assert(page_bytes&&n<=page_bytes);void *p=mmap(NULL,page_bytes,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);return p;}
void free(void *p) {assert(!munmap(p,page_bytes));}
long sysconf(int name) {assert(name==_SC_PAGESIZE&&page_bytes);return (long)page_bytes;}
int puts(const char *message) {
 size_t n=0;while(message[n]){assert(n<128);n++;}
 assert(call6(64,1,(long)message,(long)n,0,0,0)==(long)n);
 static const char newline[]="\n";assert(call6(64,1,(long)newline,1,0,0,0)==1);return 0;
}
void gcr_a53_pass(unsigned cases) {assert(cases==2527);puts("GCR_A53_PASS2527");}
extern int main(void);
long gcr_a53_entry(const unsigned long *stack) {
 unsigned long argc=stack[0];assert(argc<32);const unsigned long *p=stack+argc+2;
 unsigned limit=0;while(*p){assert(limit++<4096);p++;}p++;
 limit=0;while(p[0]){assert(limit++<128);if(p[0]==6)page_bytes=p[1];p+=2;}
 assert(page_bytes>=4096&&page_bytes<=65536&&(page_bytes&(page_bytes-1))==0);
 return main();
}
__asm__(".global _start\n_start:\nmov x0,sp\nbl gcr_a53_entry\nmov x8,#93\nsvc #0\n");
