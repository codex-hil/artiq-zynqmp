/* SPDX-License-Identifier: LGPL-3.0-or-later */
#define _GNU_SOURCE
#include "gic_frame_view_ram.h"
#include "frame_fixture.h"
#ifdef GFV_TEST_A53
#include "gic_frame_view_a53_support.h"
#else
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
#endif
#if defined(GFV_ENABLE_RAM_ONLY) && GFV_ENABLE_RAM_ONLY
static unsigned cases;
static void rejected(enum gfv_status expected,struct gfv_view *out,size_t size,const unsigned char *raw,size_t count,uint64_t sp,const struct gfv_banked *ctx,size_t ctxsize,const uint8_t *hash,size_t hashsize) {
 struct gfv_view before=*out;
 assert(gfv_decode(out,size,raw,count,sp,ctx,ctxsize,hash,hashsize)==expected);
 assert(!memcmp(&before,out,sizeof before));cases++;
}
#endif
int main(void) {
#ifdef GFV_FORCE_FAILURE
 assert(0);
#endif
 struct gfv_view out;memset(&out,0xa5,sizeof out);
#if !defined(GFV_ENABLE_RAM_ONLY) || !GFV_ENABLE_RAM_ONLY
 struct gfv_view before=out;
 assert(gfv_decode(&out,sizeof out,(const unsigned char*)1,176,16,(const struct gfv_banked*)1,1,(const uint8_t*)1,32)==GFV_DISABLED);
 assert(!memcmp(&out,&before,sizeof out));unsigned slot=99;assert(!gfv_slot_for_register(0,&slot)&&slot==99);
 puts("PASS disabled no access");return 0;
#else
 unsigned char raw[176];for(unsigned i=0;i<176;i++)raw[i]=(unsigned char)(i*17+3);
 unsigned char original[176];memcpy(original,raw,176);
 struct gfv_banked ctx={.elr=0x1000c,.spsr=0x3cd,.cpu=0,.view=0,.handler_el=3,.same_stack_claim=1,.synthetic=1};
 struct gfv_banked prior=ctx;
 for(unsigned alignment=0;alignment<16;alignment++) {
  unsigned char *allocation=malloc(176+alignment);assert(allocation);unsigned char *input=allocation+alignment;memcpy(input,raw,176);
  assert(gfv_decode(&out,sizeof out,input,176,0x3fff50,&ctx,sizeof ctx,fixture_hash,32)==GFV_WITH_BANKED);
  assert(out.banked_known&&out.interrupted_sp_known&&out.interrupted_sp==0x400000&&out.elr==ctx.elr&&out.spsr==ctx.spsr);
  assert(!out.hardware_admitted&&!out.runtime_admitted&&!out.physical_complete);
  for(unsigned reg=0;reg<31;reg++) {
   unsigned slot=99;int known=gfv_slot_for_register(reg,&slot);
   if(fixture_offsets[reg]<0)assert(!known&&slot==99);
   else {
    assert(known&&slot==(unsigned)fixture_offsets[reg]/8);uint64_t value=0;
    for(unsigned j=0;j<8;j++)value|=(uint64_t)input[fixture_offsets[reg]+j]<<(8*j);
    assert(out.slots[slot]==value);
   }
  }
  assert(!memcmp(input,original,176)&&!memcmp(&ctx,&prior,sizeof ctx));free(allocation);cases++;
 }
 for(unsigned byte=0;byte<176;byte++)for(unsigned bit=0;bit<8;bit++) {
  raw[byte]^=(unsigned char)(1u<<bit);
  assert(gfv_decode(&out,sizeof out,raw,176,0x3fff50,NULL,0,fixture_hash,32)==GFV_INTEGER_ONLY);
  assert(!out.banked_known&&!out.interrupted_sp_known);
  uint64_t expected=0;for(unsigned i=0;i<8;i++)expected|=(uint64_t)raw[(byte/8)*8+i]<<(i*8);
  assert(out.slots[byte/8]==expected);raw[byte]^=(unsigned char)(1u<<bit);cases++;
 }
 for(size_t length=0;length<=208;length++)if(length!=176)rejected(GFV_INVALID,&out,sizeof out,(const unsigned char*)1,length,16,NULL,0,fixture_hash,32);
 for(size_t length=0;length<sizeof out;length++)rejected(GFV_INVALID,&out,length,raw,176,16,NULL,0,fixture_hash,32);
 for(unsigned bit=0;bit<256;bit++) {
  uint8_t hash[32];memcpy(hash,fixture_hash,32);hash[bit/8]^=(uint8_t)(1u<<(bit%8));
  rejected(GFV_INVALID,&out,sizeof out,raw,176,16,NULL,0,hash,32);
 }
 for(size_t n=0;n<sizeof ctx;n++)rejected(GFV_INVALID,&out,sizeof out,raw,176,16,(const struct gfv_banked*)1,n,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,NULL,176,16,NULL,0,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,raw,176,16,NULL,1,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,raw,176,16,NULL,0,NULL,32);
 rejected(GFV_INVALID,&out,sizeof out,raw,176,0,NULL,0,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,raw,176,17,NULL,0,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,raw,176,UINT64_MAX-15,NULL,0,fixture_hash,32);
 rejected(GFV_INVALID,&out,sizeof out,(const unsigned char*)(UINTPTR_MAX-15),176,16,NULL,0,fixture_hash,32);
 for(size_t length=0;length<65;length++)if(length!=32)rejected(GFV_INVALID,&out,sizeof out,raw,176,16,NULL,0,(const uint8_t*)1,length);
 assert(gfv_decode(NULL,sizeof out,raw,176,16,NULL,0,fixture_hash,32)==GFV_INVALID);cases++;
 assert(gfv_decode((struct gfv_view*)(UINTPTR_MAX-15),sizeof out,raw,176,16,NULL,0,fixture_hash,32)==GFV_INVALID);cases++;
 unsigned char *unaligned=malloc(sizeof out+1);assert(unaligned);memset(unaligned,0x55,sizeof out+1);
 assert(gfv_decode((struct gfv_view*)(unaligned+1),sizeof out,raw,176,16,NULL,0,fixture_hash,32)==GFV_INVALID);
 for(size_t i=0;i<sizeof out+1;i++)assert(unaligned[i]==0x55);
 free(unaligned);cases++;
 struct gfv_banked bad=ctx;bad.synthetic=0;rejected(GFV_INVALID,&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32);
 bad=ctx;bad.cpu=1;rejected(GFV_INVALID,&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32);
 bad=ctx;bad.view=2;rejected(GFV_INVALID,&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32);
 bad=ctx;bad.handler_el=1;rejected(GFV_INVALID,&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32);
 bad=ctx;bad.same_stack_claim=2;rejected(GFV_INVALID,&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32);
 bad=ctx;bad.view=1;assert(gfv_decode(&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32)==GFV_WITH_BANKED);cases++;
 bad=ctx;bad.same_stack_claim=0;assert(gfv_decode(&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32)==GFV_WITH_BANKED&&!out.interrupted_sp_known);cases++;
 bad=ctx;bad.spsr=5;assert(gfv_decode(&out,sizeof out,raw,176,16,&bad,sizeof bad,fixture_hash,32)==GFV_WITH_BANKED&&!out.interrupted_sp_known);cases++;
 rejected(GFV_OVERLAP,&out,sizeof out,(const unsigned char*)&out,176,16,NULL,0,fixture_hash,32);
 rejected(GFV_OVERLAP,&out,sizeof out,raw,176,16,NULL,0,(const uint8_t*)&out,32);
 rejected(GFV_OVERLAP,&out,sizeof out,raw,176,16,(const struct gfv_banked*)&out,sizeof ctx,fixture_hash,32);
 /* Real guard page proves the decoder does not read byte177 at the end. */
 long page=sysconf(_SC_PAGESIZE);assert(page>176);unsigned char *area=mmap(NULL,(size_t)page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(area!=MAP_FAILED);
 assert(!mprotect(area+page,(size_t)page,PROT_NONE));memcpy(area+page-176,raw,176);
 assert(gfv_decode(&out,sizeof out,area+page-176,176,16,NULL,0,fixture_hash,32)==GFV_INTEGER_ONLY);assert(!munmap(area,(size_t)page*2));cases++;
 unsigned slot=99;assert(!gfv_slot_for_register(31,&slot)&&slot==99);assert(!gfv_slot_for_register(0,NULL));
 assert(!memcmp(raw,original,176)&&!memcmp(&ctx,&prior,sizeof ctx));
#ifdef GFV_TEST_A53
 gfv_a53_pass(cases);
#else
 printf("PASS %u native RAM decode controls\n",cases);
#endif
 return 0;
#endif
}
