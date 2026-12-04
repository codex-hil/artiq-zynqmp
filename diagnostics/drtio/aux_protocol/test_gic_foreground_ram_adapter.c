/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_foreground_ram_adapter.h"
#ifdef GOA_TEST_A53
#include "gic_mock_a53_support.h"
#else
#include <assert.h>
#include <stdio.h>
#endif
static unsigned scenario,typer,calls,turn,network_turn,worker_turn;
static int doomed(void *opaque,unsigned view,struct gmo_context *out) {(void)opaque;(void)view;(void)out;assert(0);return -1;}
static int entry(void) {
 assert(network_turn==turn&&worker_turn==turn);
 struct gmo_callbacks other={doomed,NULL,NULL};
 assert(goa_arm(&other)==GOA_BUSY);
 assert(goa_poll(0)==GOA_BUSY);
 assert(goa_peek(0)==NULL&&goa_peek(1)==NULL);
 if(scenario==3&&calls++==1)return 2;
 if(scenario==4&&calls++==0)return 1;
 return 0;
}
static int context(void *opaque,unsigned view,struct gmo_context *out) {
 (void)opaque;unsigned before=calls;int rc=entry();if(calls==before)calls++;
 if(rc)return rc;
 *out=(struct gmo_context){view,scenario==9?1u:0u,3,0};return 0;
}
static int read_word(void *opaque,unsigned view,uint64_t address,uint32_t *out) {
 (void)opaque;(void)view;unsigned before=calls;int rc=entry();if(calls==before)calls++;
 if(rc)return rc;
 assert(address!=GMO_CPU+12&&address!=GMO_CPU+16&&address!=GMO_CPU+32&&address!=GMO_CPU+36&&address!=UINT64_C(0xf9030000));
 *out=address==GMO_DIST+4?typer:0;return 0;
}
int main(int argc,char **argv) {
#ifdef GOA_FORCE_FAILURE
 assert(0);
#endif
 assert(argc==2&&argv[1][0]>='0'&&argv[1][0]<='9'&&!argv[1][1]);scenario=(unsigned)(argv[1][0]-'0');
 typer=scenario==0?0:scenario==2?31:6;
 struct gmo_callbacks cb={context,read_word,NULL};
#if !defined(GOA_ENABLE_RAM_ONLY) || !GOA_ENABLE_RAM_ONLY
 for(unsigned i=0;i<30;i++)assert(goa_arm(&cb)==GOA_DISABLED&&goa_poll(i&1)==GOA_DISABLED&&!goa_peek(i&1));
 assert(calls==0);
#else
 assert(goa_poll(0)==GOA_IDLE&&!goa_peek(0));
 if(scenario==7) {
  assert(goa_arm(NULL)==GOA_FAULT);assert(goa_arm(&cb)==GOA_ALREADY_ARMED);
  assert(goa_poll(0)==GOA_FAULT&&!goa_peek(0)&&!calls);
 } else {
  assert(goa_arm(&cb)==GOA_PROGRESS);
  struct gmo_callbacks bad={doomed,NULL,NULL};
  assert(goa_arm(&bad)==GOA_ALREADY_ARMED); /* cannot replace owner metadata */
  enum goa_status state=GOA_PROGRESS;
  while(state==GOA_PROGRESS) {
   assert(turn<2000);turn++;network_turn++;worker_turn++;
   unsigned before=calls;unsigned blocked=scenario==8 || (scenario==5&&turn%4<2);
   state=goa_poll(blocked);
   assert(calls-before<=1);if(blocked)assert(calls==before);
   if(scenario==8&&turn==100){assert(state==GOA_PROGRESS&&!calls&&!goa_peek(0));break;}
  }
  if(scenario==3||scenario==9)assert(state==GOA_FAULT&&!goa_peek(0));
  else if(scenario==4)assert(state==GOA_INCOMPLETE&&!goa_peek(0));
  else if(scenario!=8) {
   assert(state==GOA_READY&&goa_peek(0)&&goa_peek(0)->valid);
   assert(goa_arm(&cb)==GOA_ALREADY_ARMED);
   if(scenario==6)assert(!goa_peek(1));else assert(goa_poll(1)==GOA_WITHDRAWN);
   assert(goa_poll(0)==GOA_WITHDRAWN&&!goa_peek(0));
  }
  unsigned saved=calls;
  for(unsigned i=0;i<10;i++){goa_poll(scenario==8);assert(!goa_peek(0));}
  assert(calls==saved);
 }
#endif
#ifdef GOA_TEST_A53
 gic_test_pass(scenario);
#else
 printf("PASS adapter_case=%u calls=%u\n",scenario,calls);
#endif
 return 0;
}
