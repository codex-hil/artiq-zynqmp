/* SPDX-License-Identifier: LGPL-3.0-or-later */
#define _GNU_SOURCE
#include "gic_capture_record_ram.h"
#ifdef GCR_TEST_A53
#include "gic_capture_record_a53_support.h"
#else
#include <assert.h>
#include <string.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
#endif
_Static_assert(sizeof(struct gcr_raw_context)==56,"seven raw words");
_Static_assert(sizeof(struct gcr_record)==328,"owned record layout");
#if defined(GCR_ENABLE_RAM_ONLY) && GCR_ENABLE_RAM_ONLY
static unsigned cases;
static void record_ok(const struct gcr_record *r,const uint8_t *raw,const struct gcr_raw_context *ctx,unsigned source) {
 assert(!memcmp(r->saved,raw,176)&&!memcmp(&r->context,ctx,sizeof *ctx));
 assert(r->schema==1&&r->frame_bytes==176&&r->context_bytes==56&&r->source_kind==source);
 for(unsigned i=0;i<32;i++)assert(!r->image_sha256[i]);
 assert(!r->request_id&&!r->image_known&&!r->security_view_known&&!r->request_known&&!r->cpu_known&&!r->far_valid_known);
 assert(!r->hardware_admitted&&!r->runtime_admitted&&!r->physical_complete&&!r->recovery_performed&&!r->handler_installed);
}
static void reject(enum gcr_status expected,struct gcr_record *out,size_t os,const uint8_t *raw,size_t n,const struct gcr_raw_context *ctx,size_t cs,unsigned kind) {
 struct gcr_record before;memcpy(&before,out,sizeof before);
 assert(gcr_build(out,os,raw,n,ctx,cs,kind)==expected);assert(!memcmp(&before,out,sizeof before));cases++;
}
#endif
int main(void) {
#ifdef GCR_FORCE_FAILURE
 assert(0);
#endif
 struct gcr_record out;memset(&out,0xa5,sizeof out);
#if !defined(GCR_ENABLE_RAM_ONLY) || !GCR_ENABLE_RAM_ONLY
 struct gcr_record before;memcpy(&before,&out,sizeof out);
 assert(gcr_build(&out,sizeof out,(const uint8_t*)1,176,(const struct gcr_raw_context*)1,56,1)==GCR_DISABLED);
 assert(!memcmp(&out,&before,sizeof out));puts("PASS disabled no access");return 0;
#else
 uint8_t raw[176];for(unsigned i=0;i<176;i++)raw[i]=(uint8_t)(i*17+3);
 uint8_t raw_before[176];memcpy(raw_before,raw,176);
 struct gcr_raw_context ctx={0x1000c,0x3cd,0x96000010,0xf9010004,0x80000000,12,0x3c0},ctx_before=ctx;
 for(unsigned kind=1;kind<=2;kind++)for(unsigned alignment=0;alignment<16;alignment++) {
  uint8_t *allocation=malloc(176+alignment);assert(allocation);uint8_t *p=allocation+alignment;memcpy(p,raw,176);
  assert(gcr_build(&out,sizeof out,p,176,&ctx,sizeof ctx,kind)==GCR_COPIED_UNVERIFIED);record_ok(&out,raw,&ctx,kind);
  memset(p,0,176);free(allocation);record_ok(&out,raw,&ctx,kind);cases++;
 }
 for(unsigned byte=0;byte<176;byte++)for(unsigned bit=0;bit<8;bit++) {
  raw[byte]^=(uint8_t)(1u<<bit);assert(gcr_build(&out,sizeof out,raw,176,&ctx,sizeof ctx,1)==GCR_COPIED_UNVERIFIED);record_ok(&out,raw,&ctx,1);raw[byte]^=(uint8_t)(1u<<bit);cases++;
 }
 for(unsigned byte=0;byte<sizeof ctx;byte++)for(unsigned bit=0;bit<8;bit++) {
  struct gcr_raw_context changed=ctx;((uint8_t*)&changed)[byte]^=(uint8_t)(1u<<bit);
  assert(gcr_build(&out,sizeof out,raw,176,&changed,sizeof changed,2)==GCR_COPIED_UNVERIFIED);record_ok(&out,raw,&changed,2);cases++;
 }
 for(size_t n=0;n<=208;n++)if(n!=176)reject(GCR_INVALID,&out,sizeof out,(const uint8_t*)1,n,&ctx,sizeof ctx,1);
 for(size_t n=0;n<sizeof out;n++)reject(GCR_INVALID,&out,n,raw,176,&ctx,sizeof ctx,1);
 for(size_t n=0;n<=80;n++)if(n!=56)reject(GCR_INVALID,&out,sizeof out,raw,176,(const struct gcr_raw_context*)1,n,1);
 for(unsigned kind=0;kind<16;kind++)if(kind!=1&&kind!=2)reject(GCR_INVALID,&out,sizeof out,raw,176,&ctx,sizeof ctx,kind);
 reject(GCR_INVALID,&out,sizeof out,NULL,176,&ctx,sizeof ctx,1);
 reject(GCR_INVALID,&out,sizeof out,raw,176,NULL,56,1);
 reject(GCR_INVALID,&out,sizeof out,(const uint8_t*)(UINTPTR_MAX-15),176,&ctx,sizeof ctx,1);
 reject(GCR_INVALID,&out,sizeof out,raw,176,(const struct gcr_raw_context*)(UINTPTR_MAX-7),56,1);
 reject(GCR_OVERLAP,&out,sizeof out,(const uint8_t*)&out,176,&ctx,sizeof ctx,1);
 reject(GCR_OVERLAP,&out,sizeof out,raw,176,(const struct gcr_raw_context*)&out,56,1);
 assert(gcr_build(NULL,sizeof out,raw,176,&ctx,sizeof ctx,1)==GCR_INVALID);cases++;
 uint8_t *unaligned=malloc(sizeof out+1);assert(unaligned);memset(unaligned,0x55,sizeof out+1);
 assert(gcr_build((struct gcr_record*)(unaligned+1),sizeof out,raw,176,&ctx,sizeof ctx,1)==GCR_INVALID);
 for(size_t i=0;i<sizeof out+1;i++)assert(unaligned[i]==0x55);
 free(unaligned);cases++;
 /* Borrowed frame/context become inaccessible; owned record must remain usable. */
 long page=sysconf(_SC_PAGESIZE);assert(page>(long)sizeof out);
 uint8_t *source=mmap(NULL,(size_t)page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
 uint8_t *target=mmap(NULL,(size_t)page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
 uint8_t *context=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
 assert(source!=MAP_FAILED&&target!=MAP_FAILED&&context!=MAP_FAILED);
 assert(!mprotect(source+page,(size_t)page,PROT_NONE)&&!mprotect(target+page,(size_t)page,PROT_NONE));
 memcpy(source+page-176,raw,176);memcpy(context,&ctx,sizeof ctx);
 struct gcr_record *owned=(struct gcr_record*)(target+page-sizeof out);
 assert(gcr_build(owned,sizeof *owned,source+page-176,176,(const struct gcr_raw_context*)context,56,2)==GCR_COPIED_UNVERIFIED);
 assert(!memcmp(source+page-176,raw,176)&&!memcmp(context,&ctx,56));
 memset(source+page-176,0,176);memset(context,0,56);
 assert(!mprotect(source,(size_t)page,PROT_NONE)&&!mprotect(context,(size_t)page,PROT_NONE));
 record_ok(owned,raw,&ctx,2);
 assert(!munmap(source,(size_t)page*2)&&!munmap(target,(size_t)page*2)&&!munmap(context,(size_t)page));cases++;
 assert(!memcmp(raw,raw_before,176)&&!memcmp(&ctx,&ctx_before,sizeof ctx));
#ifdef GCR_TEST_A53
 gcr_a53_pass(cases);
#else
 printf("PASS %u owned RAM record controls\n",cases);
#endif
 return 0;
#endif
}
