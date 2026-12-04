/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifdef GOC_ENABLE_MOCK_ONLY
#define GMO_ENABLE_MOCK_ONLY
#endif
#include "gic_observer_cursor_mock.h"
#ifdef GOC_TEST_A53
#include "gic_mock_a53_support.h"
#else
#include <assert.h>
#include <stdio.h>
#endif
static struct goc_cursor cursor;
static unsigned callbacks,typer,network_turn,worker_turn,turn,fail_at,reenter;
static int fail_code;
static unsigned bad_context,bad_view;static uint64_t bad_address;static uint32_t bad_word;
static uint64_t last_address;
static int context(void *opaque,unsigned view,struct gmo_context *out) {
 (void)opaque;assert(network_turn==turn&&worker_turn==turn);
 if(reenter) {
  assert(goc_step(&cursor,0)==GOC_BUSY);
  assert(goc_arm(&cursor,NULL)==GOC_BUSY);
  assert(!goc_publish(&cursor,0));
 }
 if(callbacks++==fail_at)return fail_code;
 *out=(struct gmo_context){view,bad_context,3,0};return 0;
}
static int read_word(void *opaque,unsigned view,uint64_t address,uint32_t *out) {
 struct gmo_context unused;
 int rc=context(opaque,view,&unused);if(rc)return rc;
 last_address=address;
 assert(address!=GMO_CPU+12 && address!=GMO_CPU+16 && address!=GMO_CPU+32 && address!=GMO_CPU+36 && address!=GMO_CPU+0x1000 && address!=UINT64_C(0xf9030000));
 uint32_t value=(uint32_t)address ^ (view*UINT32_C(0x10204081));
 if(address==GMO_DIST+4)value=typer;
 if(address==GMO_CPU+4 || address==GMO_CPU+0x14)value&=255;
 if(address==GMO_CPU+8 || address==GMO_CPU+0x1c)value&=7;
 if(typer==31 && address==GMO_DIST+0x17c)value&=UINT32_C(0x0fffffff);
 if(address==bad_address && view==bad_view)value=bad_word;
 *out=value;return 0;
}
static void fresh(void) {
 /* Harness-only reset between independent owners/cases; no product reset API. */
 memset(&cursor,0,sizeof(cursor));callbacks=turn=network_turn=worker_turn=0;last_address=bad_address=0;bad_view=bad_word=bad_context=0;fail_at=~0u;
}
static enum goc_phase tick(unsigned blocked) {
 turn++;network_turn++;worker_turn++;
 unsigned before=callbacks,clear=cursor.clear_offset;
 enum goc_phase phase=goc_step(&cursor,blocked);
 assert(callbacks-before<=1 && cursor.clear_offset-clear<=64u);
 assert(!(callbacks!=before && cursor.clear_offset!=clear));
 if(blocked)assert(callbacks==before && cursor.clear_offset==clear);
 return phase;
}
int main(void) {
#ifdef GOC_FORCE_FAILURE
 assert(0);
#endif
 struct gmo_callbacks cb={context,read_word,0};unsigned checks=0;
#ifndef GOC_ENABLE_MOCK_ONLY
 fresh();assert(goc_arm(&cursor,&cb)==GOC_DISABLED);
 for(unsigned i=0;i<100;i++){assert(tick(i&1)==GOC_DISABLED);assert(!goc_publish(&cursor,0));}
 assert(!callbacks&&!cursor.clear_offset);checks++;
#else
 for(typer=0;typer<32;typer++) {
  fresh();reenter=1;assert(goc_arm(&cursor,&cb)==GOC_CLEAR);
  while(cursor.phase!=GOC_DONE) {
   assert(turn<2000);assert(!goc_publish(&cursor,0));tick(turn%7==0);
  }
  unsigned total_callbacks=callbacks;
  const struct gmo_result *out=goc_publish(&cursor,0);
  assert(out&&out->valid&&out->banks[0].count==out->banks[1].count);
  assert(callbacks==2+2*out->banks[0].count);checks++;
  static struct gmo_result reference;
  reenter=0;callbacks=0;
  assert(gmo_observe(&reference,sizeof(reference),&cb)==GMO_COMPLETE_SYNTHETIC);
  assert(memcmp(out->banks,reference.banks,sizeof(reference.banks))==0);
  assert(callbacks==total_callbacks);reenter=1;checks++;
  assert(goc_arm(&cursor,&cb)==GOC_DONE);assert(!goc_publish(&cursor,1));
  assert(!goc_publish(&cursor,0));tick(0);assert(!goc_publish(&cursor,0));checks++;
  for(unsigned boundary=0;boundary<total_callbacks;boundary++)for(int code=1;code<=2;code++) {
   fresh();fail_at=boundary;fail_code=code;assert(goc_arm(&cursor,&cb)==GOC_CLEAR);
   while(cursor.phase!=GOC_FAULT){assert(turn<2000);tick(0);assert(!goc_publish(&cursor,0));}
   assert(callbacks==boundary+1 && cursor.staging.status==(code==1?GMO_INCOMPLETE:GMO_READ_ERROR));
   unsigned saved=callbacks;
   for(unsigned i=0;i<3;i++){tick(0);assert(!goc_publish(&cursor,0));}
   assert(callbacks==saved&&goc_arm(&cursor,&cb)==GOC_FAULT);checks++;
  }
 }
 const uint64_t invalid_addresses[]={GMO_CPU+4,GMO_CPU+8,GMO_CPU+0x1c,GMO_CPU+0x14,GMO_DIST+0x17c,GMO_DIST+4};
 const uint32_t invalid_words[]={256,8,8,256,UINT32_C(0x80000000),0};
 for(unsigned index=0;index<6;index++) {
  fresh();typer=31;bad_address=invalid_addresses[index];bad_view=1;bad_word=invalid_words[index];
  assert(goc_arm(&cursor,&cb)==GOC_CLEAR);
  while(cursor.phase!=GOC_FAULT){assert(turn<2000);tick(0);assert(!goc_publish(&cursor,0));}
  assert(cursor.staging.status==GMO_INVALID);checks++;
 }
 fresh();bad_context=1;assert(goc_arm(&cursor,&cb)==GOC_CLEAR);
 while(cursor.phase!=GOC_FAULT){assert(turn<2000);tick(0);}
 assert(callbacks==1&&!goc_publish(&cursor,0));checks++;
 fresh();assert(goc_arm(&cursor,NULL)==GOC_FAULT);assert(!callbacks&&!goc_publish(&cursor,0));checks++;
#endif
#ifdef GOC_TEST_A53
 gic_test_pass(checks);
#else
 printf("PASS cursor_checks=%u max_clear=%u bytes=%zu\n",checks,GOC_CLEAR_BUDGET,sizeof(cursor));
#endif
 return 0;
}
