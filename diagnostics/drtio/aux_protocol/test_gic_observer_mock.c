/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_observer_mock.h"
#ifdef GMO_TEST_A53
#include "gic_mock_a53_support.h"
#else
#include <assert.h>
#include <stdio.h>
#endif
static unsigned calls,contexts,typer,fail_at,unavailable_view,ctx_error;
static int fail_code;
static uint64_t bad_address;static uint32_t bad_word;static unsigned bad_view;
static unsigned seen[2];
static unsigned char visited[2][2048];
static uint64_t addresses[2][GMO_MAX_WORDS];
static int context(void *opaque,unsigned view,struct gmo_context *out) {
 (void)opaque;contexts++;
 if(view==unavailable_view)return 1;
 *out=(struct gmo_context){view,ctx_error?1u:0u,3,0};return 0;
}
static int read_word(void *opaque,unsigned view,uint64_t address,uint32_t *word) {
 (void)opaque;
 assert(address!=GMO_CPU+12 && address!=GMO_CPU+16 && address!=GMO_CPU+32 && address!=GMO_CPU+0x1000);
 assert(seen[view]<GMO_MAX_WORDS);
 unsigned index=address>=GMO_CPU?1024u+(unsigned)((address-GMO_CPU)/4):(unsigned)((address-GMO_DIST)/4);
 assert(index<2048&&!visited[view][index]);visited[view][index]=1;
 addresses[view][seen[view]++]=address;
 if(calls++==fail_at)return fail_code;
 *word=address==GMO_DIST+4?typer:0;
 if(address==bad_address&&view==bad_view)*word=bad_word;
 return 0;
}
static void reset(void){calls=contexts=ctx_error=0;bad_address=0;bad_word=bad_view=0;fail_at=~0u;unavailable_view=~0u;memset(seen,0,sizeof(seen));memset(visited,0,sizeof(visited));}
int main(void) {
 static struct { uint64_t before;struct gmo_result result;uint64_t after; } guard;
#ifdef GMO_FORCE_FAILURE
 assert(0);
#endif
 guard.before=0x1234;guard.after=0x5678;
 struct gmo_callbacks cb={context,read_word,0};unsigned checks=0;
 struct gmo_result *out=&guard.result;
 reset();memset(out,0xa5,sizeof(*out));
 assert(gmo_observe(out,sizeof(*out)-1,&cb)==GMO_INVALID);
 for(size_t i=0;i<sizeof(*out);i++)assert(((unsigned char*)out)[i]==0xa5);
 assert(!calls&&!contexts);checks++;
#ifndef GMO_ENABLE_MOCK_ONLY
 assert(gmo_observe(out,sizeof(*out),&cb)==GMO_DISABLED);
 assert(!out->valid&&!calls&&!contexts);checks++;
#else
 for(unsigned t=0;t<32;t++) {
  typer=t;reset();assert(gmo_observe(out,sizeof(*out),&cb)==GMO_COMPLETE_SYNTHETIC);
  assert(out->valid&&contexts==2);unsigned total=calls;
  assert(out->banks[0].count==total/2&&out->banks[1].count==total/2);checks++;
  for(unsigned boundary=0;boundary<total;boundary++)for(int code=1;code<=2;code++) {
   reset();fail_at=boundary;fail_code=code;
   assert(gmo_observe(out,sizeof(*out),&cb)==(code==1?GMO_INCOMPLETE:GMO_READ_ERROR));
   assert(!out->valid&&calls==boundary+1);
   for(size_t i=0;i<sizeof(out->banks);i++)assert(((unsigned char*)out->banks)[i]==0);
   checks++;
  }
 }
 for(unsigned view=0;view<2;view++) {
  reset();unavailable_view=view;
  assert(gmo_observe(out,sizeof(*out),&cb)==GMO_INCOMPLETE);
  assert(!out->valid&&contexts==view+1);checks++;
 }
 const uint64_t narrow[]={GMO_CPU+4,GMO_CPU+8,GMO_CPU+0x1c,GMO_CPU+0x14,GMO_DIST+0x100+31*4,GMO_DIST+4};
 const uint32_t invalid[]={256,8,8,256,UINT32_C(0x80000000),0};
 for(unsigned j=0;j<6;j++) {
  reset();typer=31;bad_address=narrow[j];bad_word=invalid[j];bad_view=1;
  assert(gmo_observe(out,sizeof(*out),&cb)==GMO_INVALID);
  assert(!out->valid);checks++;
 }
 reset();ctx_error=1;assert(gmo_observe(out,sizeof(*out),&cb)==GMO_INVALID);
 assert(!calls&&!out->valid);checks++;
#endif
 assert(guard.before==0x1234&&guard.after==0x5678);
#ifdef GMO_TEST_A53
 gic_test_pass(checks);
#else
 printf("PASS checks=%u result_bytes=%zu max_reads=%u\n",checks,sizeof(*out),2*GMO_MAX_WORDS);
#endif
 return 0;
}
