/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Unity inclusion permits test-only reset/inspection, no public rearm API. */
#define GSV_ENABLE_RAM_ONLY 1
#include "gic_single_view_ram.c"
#include <assert.h>
#include <stdio.h>
static unsigned calls,fail_at,view_sel,typer_sel,mode;
static int enter(void) {
 calls++;
 assert(gsv_step(0)==GSV_BUSY);
 assert(gsv_arm(0,0,NULL)==GSV_BUSY);
 assert(!gsv_peek(0));
 return calls==fail_at?(mode==1?1:-1):0;
}
static int context(void *opaque,unsigned b,unsigned ending,unsigned view,struct gmo_context *out) {
 (void)opaque;assert(view==view_sel);int rc=enter();
 *out=(struct gmo_context){view,0,1,0x3c0};
 if(mode==3&&b&&ending)out->daif++;
 return rc;
}
static int read_word(void *opaque,unsigned b,enum gsv_role role,unsigned view,uint64_t addr,uint32_t *out) {
 (void)opaque;assert(view==view_sel);assert(!(view&&addr==GMO_CPU+0x1c));
 assert(addr!=GMO_CPU+0xc&&addr!=GMO_CPU+0x10&&addr!=GMO_CPU+0x20&&addr!=GMO_CPU+0x24&&addr!=GMO_CPU+0x1000&&addr!=0xf9030000);
 int rc=enter();*out=role==GSV_PAYLOAD?(uint32_t)(addr^0xa5a55a5a):typer_sel;
 if(mode==4&&b&&role==GSV_PAYLOAD)(*out)++;
 if(mode==5&&role==GSV_GEOMETRY_END)(*out)++;
 return rc;
}
static enum gsv_state run(unsigned view,unsigned typer,unsigned fail,unsigned variant) {
 memset(&gsv_owner,0,sizeof gsv_owner);calls=0;fail_at=fail;mode=variant;view_sel=view;typer_sel=typer;
 struct gsv_callbacks cb={context,read_word,NULL};assert(gsv_arm(view,typer,&cb)==GSV_CLEAR);
 assert(gsv_arm(view,typer,&cb)==GSV_ALREADY_ARMED);
 enum gsv_state state=GSV_CLEAR;
 for(unsigned turn=0;turn<5000;turn++) {
  unsigned old_calls=calls,old_clear=gsv_owner.clear_offset,old_index=gsv_owner.index;
  enum gsv_state old_state=state;
  assert(gsv_step(1)==state);assert(calls==old_calls);
  state=gsv_step(0);assert(calls-old_calls<=1);
  if(old_state==GSV_CLEAR){assert(calls==old_calls);assert(gsv_owner.clear_offset-old_clear<=64);}
  if(old_state==GSV_COMPARE){assert(calls==old_calls);assert(gsv_owner.index-old_index<=1);}
  if(state==GSV_DONE||state==GSV_FAULT||state==GSV_INCOMPLETE)return state;
 }
 assert(0);return GSV_FAULT;
}
int main(void) {
 unsigned cases=0;
 for(unsigned view=0;view<2;view++)for(unsigned typer=0;typer<32;typer++) {
  assert(run(view,typer,0,0)==GSV_DONE);unsigned total=calls;
  const struct gsv_result *r=gsv_peek(0);assert(r&&r->valid&&r->view==view&&r->other_view_unavailable);
  assert(!r->hardware_admitted&&!r->runtime_admitted&&!r->physical_complete);
  assert(r->words[0]==typer);assert(r->word_count<=645);
  assert(!gsv_peek(1));assert(gsv_step(0)==GSV_WITHDRAWN);assert(!gsv_peek(0));cases++;
  assert(run(view,typer,0,3)==GSV_FAULT);cases++;
  assert(run(view,typer,0,4)==GSV_FAULT);cases++;
  assert(run(view,typer,0,5)==GSV_FAULT);cases++;
  if(typer==0||typer==6||typer==31)for(unsigned at=1;at<=total;at++)for(unsigned variant=1;variant<=2;variant++) {
   assert(run(view,typer,at,variant)==(variant==1?GSV_INCOMPLETE:GSV_FAULT));assert(calls==at);assert(!gsv_peek(0));cases++;
  }
 }
 memset(&gsv_owner,0,sizeof gsv_owner);assert(gsv_arm(2,0,NULL)==GSV_FAULT);assert(gsv_arm(0,0,NULL)==GSV_ALREADY_ARMED);
 printf("PASS %u cases\n",cases+1);return 0;
}
