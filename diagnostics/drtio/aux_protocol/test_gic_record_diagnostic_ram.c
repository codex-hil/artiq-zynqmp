/* SPDX-License-Identifier: LGPL-3.0-or-later */
#define _GNU_SOURCE
#include "gic_record_diagnostic_ram.h"
#ifdef GRD_TEST_A53
#include "gic_capture_record_a53_support.h"
#else
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
#endif
static unsigned count;
static struct gcr_record base;
static void reject(struct gcr_record *r,size_t n,enum gcr_status s) {
 struct grd_view out,before;memset(&out,0xa5,sizeof out);before=out;
 struct gcr_record saved=*r;
 assert(grd_decode(&out,sizeof out,r,n,s)!=GRD_DIAGNOSTIC_ONLY);
 assert(!memcmp(&out,&before,sizeof out)&&!memcmp(r,&saved,sizeof saved));count++;
}
int main(void) {
#ifdef GRD_TEST_FORCE_FAILURE
 assert(0);
#endif
#if !defined(GRD_ENABLE_RAM_ONLY) || !GRD_ENABLE_RAM_ONLY
 assert(grd_decode((void*)1,0,(void*)1,0,GCR_COPIED_UNVERIFIED)==GRD_DISABLED);
 puts("GRD_DISABLED_PASS");return 0;
#else
 unsigned char raw[176];for(unsigned i=0;i<176;i++)raw[i]=(unsigned char)(i*13+7);
 struct gcr_raw_context ctx={1,2,3,4,5,12,7};
 assert(gcr_build(&base,sizeof base,raw,176,&ctx,sizeof ctx,1)==GCR_COPIED_UNVERIFIED);
 for(unsigned src=1;src<=2;src++)for(unsigned bit=0;bit<176*8;bit++) {
  struct gcr_record r=base;r.source_kind=src;r.saved[bit/8]^=1u<<(bit%8);struct gcr_record saved=r;
  struct grd_view v;memset(&v,0xa5,sizeof v);
  assert(grd_decode(&v,sizeof v,&r,sizeof r,GCR_COPIED_UNVERIFIED)==GRD_DIAGNOSTIC_ONLY);
  for(unsigned i=0;i<176;i++)assert((unsigned char)(v.slots[i/8]>>(8*(i%8)))==r.saved[i]);
  assert(!memcmp(&v.unverified_context,&ctx,sizeof ctx));
  assert(!v.saved_sp&&!v.interrupted_sp&&!v.saved_sp_known&&!v.interrupted_sp_known&&!v.banked_known);
  assert(!v.hardware_admitted&&!v.runtime_admitted&&!v.physical_complete&&!v.recovery_performed&&!v.handler_installed);
  assert(!memcmp(&r,&saved,sizeof r));count++;
 }
 /* Every metadata byte mutation must refuse, including flag high bits. */
 for(size_t i=offsetof(struct gcr_record,image_sha256);i<sizeof base;i++)for(unsigned bit=0;bit<8;bit++) {
  struct gcr_record r=base;((unsigned char*)&r)[i]^=1u<<bit;
  /* source_kind 1 -> 0 or 3 etc: the only other accepted value is 2. */
  reject(&r,sizeof r,GCR_COPIED_UNVERIFIED);
 }
 for(int s=0;s<6;s++)if(s!=GCR_COPIED_UNVERIFIED)reject(&base,sizeof base,(enum gcr_status)s);
 reject(&base,sizeof base-1,GCR_COPIED_UNVERIFIED);reject(&base,sizeof base+1,GCR_COPIED_UNVERIFIED);
 struct grd_view v,old;memset(&v,0xa5,sizeof v);old=v;
 assert(grd_decode(&v,sizeof v-1,&base,sizeof base,GCR_COPIED_UNVERIFIED)==GRD_INVALID);assert(!memcmp(&v,&old,sizeof v));count++;
 union {struct gcr_record r;struct grd_view v;} both;both.r=base;unsigned char before[sizeof both];memcpy(before,&both,sizeof both);
 assert(grd_decode(&both.v,sizeof both.v,&both.r,sizeof both.r,GCR_COPIED_UNVERIFIED)==GRD_OVERLAP);assert(!memcmp(before,&both,sizeof both));count++;
 unsigned char unaligned[sizeof base+8];memcpy(unaligned+1,&base,sizeof base);
 assert(grd_decode(&v,sizeof v,(void*)(unaligned+1),sizeof base,GCR_COPIED_UNVERIFIED)==GRD_INVALID);count++;
 long page=sysconf(_SC_PAGESIZE);void *guard=mmap(0,(size_t)page,PROT_NONE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(guard!=MAP_FAILED);
 assert(grd_decode(&v,sizeof v,guard,0,GCR_COPIED_UNVERIFIED)==GRD_INVALID);assert(!memcmp(&v,&old,sizeof v));count++;
 assert(!munmap(guard,(size_t)page));

#ifdef GRD_TEST_A53
 gcr_a53_pass(count);
#else
 printf("GRD_DIAGNOSTIC_PASS %u\n",count);
#endif
 return 0;
#endif
}
