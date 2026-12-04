/* SPDX-License-Identifier: LGPL-3.0-or-later */
#define _GNU_SOURCE
#include "gic_record_diagnostic_ram.h"
#ifdef GRD_TEST_A53
#include "gic_capture_record_a53_support.h"
#else
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#endif
static unsigned count;
static void rejected(struct grd_view *out,size_t os,const struct gcr_record *in,size_t is,enum gcr_status s) {
 struct grd_view old=*out;
 assert(grd_decode(out,os,in,is,s)!=GRD_DIAGNOSTIC_ONLY);
 assert(!memcmp(out,&old,sizeof old));count++;
}
int main(void) {
#ifdef GRD_TEST_FORCE_FAILURE
 assert(0);
#endif
 long n=sysconf(_SC_PAGESIZE);assert(n>0);size_t page=(size_t)n;
 unsigned char *map=mmap(NULL,5*page,PROT_NONE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(map!=MAP_FAILED);
#if !defined(GRD_ENABLE_RAM_ONLY) || !GRD_ENABLE_RAM_ONLY
 assert(grd_decode((void*)map,sizeof(struct grd_view),(void*)(map+page),sizeof(struct gcr_record),GCR_COPIED_UNVERIFIED)==GRD_DISABLED);
 assert(!munmap(map,5*page));puts("GRD_EDGE_DISABLED_PASS");return 0;
#else
 assert(!mprotect(map+page,page,PROT_READ|PROT_WRITE));
 struct gcr_record *r=(void*)(map+2*page-sizeof(*r));
 unsigned char bytes[176];for(unsigned i=0;i<176;i++)bytes[i]=(unsigned char)(i*17+3);
 struct gcr_raw_context context={0x1000c,0x3cd,0x96000010,0xf9010004,0x80000000,12,0x3c0};
 assert(gcr_build(r,sizeof(*r),bytes,sizeof bytes,&context,sizeof context,2)==GCR_COPIED_UNVERIFIED);
 struct gcr_record original=*r;
 struct grd_view v;assert(grd_decode(&v,sizeof v,r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_DIAGNOSTIC_ONLY);count++;
 struct grd_view stable=v;
 /* Poison then revoke the entire source page. Owned diagnostic output survives. */
 memset(r,0xa5,sizeof(*r));assert(!mprotect(map+page,page,PROT_NONE));
 for(unsigned i=0;i<176;i++)assert((unsigned char)(v.slots[i/8]>>(8*(i%8)))==bytes[i]);
 assert(!memcmp(&v.unverified_context,&context,sizeof context));assert(!memcmp(&v,&stable,sizeof v));count++;
 /* A bad current status must refuse before reading an inaccessible record. */
 rejected(&v,sizeof v,r,sizeof(*r),GCR_INVALID);
 assert(!mprotect(map+page,page,PROT_READ|PROT_WRITE));*r=original;
 /* Stale success bytes remain unchanged on refusal, so cannot prove freshness. */
 for(unsigned i=0;i<64;i++) {
  r->saved[0]=(unsigned char)i;
  assert(grd_decode(&v,sizeof v,r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_DIAGNOSTIC_ONLY);count++;
  struct grd_view old=v;
  r->schema=0;rejected(&v,sizeof v,r,sizeof(*r),GCR_COPIED_UNVERIFIED);assert(!memcmp(&v,&old,sizeof v));r->schema=1;
  rejected(&v,sizeof v,r,sizeof(*r),GCR_DISABLED);
 }
 /* All raw context bits are copied as unverified, never made banked-known. */
 for(unsigned bit=0;bit<sizeof context*8;bit++) {
  *r=original;((unsigned char*)&r->context)[bit/8]^=1u<<(bit%8);
  struct gcr_record before=*r;
  assert(grd_decode(&v,sizeof v,r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_DIAGNOSTIC_ONLY);
  assert(!memcmp(&v.unverified_context,&r->context,sizeof context)&&!memcmp(r,&before,sizeof before));
  assert(!v.banked_known&&!v.saved_sp_known&&!v.interrupted_sp_known&&!v.saved_sp&&!v.interrupted_sp);count++;
 }
 *r=original;stable=v;
 /* Both input and output are placed flush against inaccessible following pages. */
 assert(!mprotect(map+3*page,page,PROT_READ|PROT_WRITE));
 struct grd_view *edge=(void*)(map+4*page-sizeof(*edge));
 assert(grd_decode(edge,sizeof(*edge),r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_DIAGNOSTIC_ONLY);count++;
 assert(!memcmp(&edge->unverified_context,&context,sizeof context));
 rejected(&v,sizeof v,r,0,GCR_COPIED_UNVERIFIED);
 rejected(&v,sizeof v,(void*)map,sizeof(*r)-1,GCR_COPIED_UNVERIFIED);
 assert(grd_decode((void*)map,0,r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_INVALID);count++;
 /* Misaligned output is rejected without modifying its backing bytes. */
 _Alignas(struct grd_view) unsigned char storage[sizeof(struct grd_view)+8],backup[sizeof storage];
 memset(storage,0x5a,sizeof storage);memcpy(backup,storage,sizeof storage);
 assert(grd_decode((void*)(storage+1),sizeof(struct grd_view),r,sizeof(*r),GCR_COPIED_UNVERIFIED)==GRD_INVALID);
 assert(!memcmp(storage,backup,sizeof storage));count++;
 assert(!memcmp(&v,&stable,sizeof v));assert(!munmap(map,5*page));

#ifdef GRD_TEST_A53
 gcr_a53_pass(count);
#else
 printf("GRD_EDGE_PASS %u\n",count);
#endif
 return 0;
#endif
}
