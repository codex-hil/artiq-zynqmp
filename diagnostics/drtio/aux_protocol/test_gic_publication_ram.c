/* SPDX-License-Identifier: LGPL-3.0-or-later */
#define _GNU_SOURCE
#include "gic_publication_ram.h"
#ifdef GPR_TEST_A53
#include "gic_capture_record_a53_support.h"
#else
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#endif
#include "publication-vectors.h"
static unsigned count;
static uint8_t raw[176];
static struct gcr_raw_context context={1,2,3,4,5,12,7};
static void record(struct gpr_slot *s) {assert(gcr_build(&s->record,sizeof s->record,raw,176,&context,sizeof context,1)==GCR_COPIED_UNVERIFIED);}
static void output_check(const struct grd_view *v) {
 for(unsigned i=0;i<176;i++)assert((uint8_t)(v->slots[i/8]>>(8*(i%8)))==raw[i]);
 assert(!memcmp(&v->unverified_context,&context,sizeof context));
 assert(!v->saved_sp&&!v->interrupted_sp&&!v->saved_sp_known&&!v->interrupted_sp_known&&!v->banked_known);
 assert(!v->hardware_admitted&&!v->runtime_admitted&&!v->physical_complete&&!v->recovery_performed&&!v->handler_installed);
}
int main(void) {
#ifdef GPR_FORCE_FAILURE
 assert(0);
#endif
 for(unsigned i=0;i<176;i++)raw[i]=(uint8_t)(i*17+3);
#if !defined(GPR_ENABLE_RAM_ONLY) || !GPR_ENABLE_RAM_ONLY
 assert(gpr_begin((void*)1,0,1)==GPR_DISABLED);assert(gpr_fail((void*)1,0,1)==GPR_DISABLED);
 assert(gpr_finish((void*)1,0,1,(void*)1,0,(void*)1,0,1)==GPR_DISABLED);assert(gpr_take((void*)1,0,(void*)1,0)==GPR_DISABLED);
 puts("GPR_DISABLED_PASS");return 0;
#elif !defined(GCR_ENABLE_RAM_ONLY) || !GCR_ENABLE_RAM_ONLY
 struct gpr_slot s={0};assert(gpr_begin(&s,sizeof s,1)==GPR_BEGUN);
 assert(gpr_finish(&s,sizeof s,1,raw,176,&context,sizeof context,1)==GPR_CAPTURE_FAILED&&s.state==GPR_FAILED&&!s.owner);
 assert(gpr_begin(&s,sizeof s,1)==GPR_REFUSED);puts("GPR_CONSTRUCTOR_OFF_PASS");return 0;
#elif !defined(GRD_ENABLE_RAM_ONLY) || !GRD_ENABLE_RAM_ONLY
 struct gpr_slot s={0};struct grd_view out,before;memset(&out,0xa5,sizeof out);before=out;
 assert(gpr_begin(&s,sizeof s,1)==GPR_BEGUN);assert(gpr_finish(&s,sizeof s,1,raw,176,&context,sizeof context,1)==GPR_PUBLISHED_UNVERIFIED);
 struct gpr_slot old=s;assert(gpr_take(&s,sizeof s,&out,sizeof out)==GPR_DISABLED);
 assert(!memcmp(&s,&old,sizeof s)&&!memcmp(&out,&before,sizeof out));puts("GPR_CONSUMER_OFF_PASS");return 0;
#else
 for(size_t i=0;i<sizeof cases/sizeof cases[0];i++) {
  const struct vector *v=&cases[i];struct gpr_slot s;memset(&s,0,sizeof s);s.state=v->initial;s.owner=s.state==GPR_WRITING?1:0;
  if(s.state==GPR_READY||s.state==GPR_TAKEN)record(&s);
  struct grd_view out;memset(&out,0xa5,sizeof out);
  for(unsigned j=0;j<3;j++) {
   struct gpr_slot old=s;struct grd_view before=out;enum gpr_status status;
   switch(v->op[j]) {
   case 0:status=gpr_begin(&s,sizeof s,1);break;
   case 1:status=gpr_finish(&s,sizeof s,1,raw,176,&context,sizeof context,1);break;
   case 2:status=gpr_fail(&s,sizeof s,1);break;
   case 3:status=gpr_finish(&s,sizeof s,1,raw,176,&context,sizeof context,0);break;
   case 4:status=gpr_take(&s,sizeof s,&out,sizeof out);break;
   case 5:status=gpr_take(&s,sizeof s,&out,sizeof out-1);break;
   case 6:status=gpr_finish(&s,sizeof s,2,raw,176,&context,sizeof context,1);break;
   default:status=GPR_REFUSED;break; /* no rearm/unknown operation API */
   }
   assert(status==v->status[j]&&s.state==v->state[j]&&s.owner==v->owner[j]);
   if(status==GPR_TAKEN_UNVERIFIED){output_check(&out);assert(!memcmp(&s.record,&old.record,sizeof s.record));}
   else assert(!memcmp(&out,&before,sizeof out));
   if(status==GPR_REFUSED||status==GPR_INVALID)assert(!memcmp(&s,&old,sizeof s));
   if(status==GPR_PUBLISHED_UNVERIFIED){assert(!memcmp(s.record.saved,raw,176));assert(!memcmp(&s.record.context,&context,sizeof context));}
   count++;
  }
 }
 /* Boundary, alias and malformed-record refusals do not consume/release state. */
 struct gpr_slot s={0};struct grd_view out;memset(&out,0xa5,sizeof out);
 assert(gpr_begin(&s,sizeof s,1)==GPR_BEGUN);struct gpr_slot old=s;
 assert(gpr_finish(&s,sizeof s,1,s.record.saved,176,&context,sizeof context,1)==GPR_INVALID);assert(!memcmp(&s,&old,sizeof s));count++;
 assert(gpr_finish(&s,sizeof s,1,raw,175,&context,sizeof context,1)==GPR_INVALID);assert(!memcmp(&s,&old,sizeof s));count++;
 assert(gpr_begin(&s,sizeof s-1,1)==GPR_INVALID);assert(!memcmp(&s,&old,sizeof s));count++;
 assert(gpr_finish(&s,sizeof s,1,raw,176,&context,sizeof context,1)==GPR_PUBLISHED_UNVERIFIED);s.record.image_known=1;old=s;struct grd_view before=out;
 assert(gpr_take(&s,sizeof s,&out,sizeof out)==GPR_INVALID);assert(!memcmp(&s,&old,sizeof s)&&!memcmp(&out,&before,sizeof out));count++;
 union {struct gpr_slot s;struct grd_view v;} both;both.s=s;unsigned char backup[sizeof both];memcpy(backup,&both,sizeof both);
 assert(gpr_take(&both.s,sizeof both.s,&both.v,sizeof both.v)==GPR_INVALID);assert(!memcmp(backup,&both,sizeof both));count++;
 long page=sysconf(_SC_PAGESIZE);void *guard=mmap(0,(size_t)page,PROT_NONE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(guard!=MAP_FAILED);
 assert(gpr_begin(guard,0,1)==GPR_INVALID);assert(gpr_take(&s,sizeof s,guard,0)==GPR_INVALID);assert(!munmap(guard,(size_t)page));count+=2;

#ifdef GPR_TEST_A53
 gcr_a53_pass(count);
#else
 printf("GPR_RAM_PASS %u\n",count);
#endif
 return 0;
#endif
}
