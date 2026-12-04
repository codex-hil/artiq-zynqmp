/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_single_view_ram.h"
#if defined(GSV_ENABLE_RAM_ONLY) && GSV_ENABLE_RAM_ONLY
struct gsv_data { uint32_t words[2][645];struct gmo_context context[2][2]; };
_Alignas(64) static struct {
 struct gsv_data data;struct gsv_result result;struct gsv_callbacks callbacks;
 enum gsv_state state;unsigned used,active,view,bookend,index,count,slots,clear_offset;
 uint32_t typer;
} gsv_owner;
static void gsv_fail(int unavailable) {
 gsv_owner.result.valid=0;gsv_owner.state=unavailable?GSV_INCOMPLETE:GSV_FAULT;
}
static int gsv_context_equal(const struct gmo_context *a,const struct gmo_context *b) {
 return a->view==b->view&&a->cpu==b->cpu&&a->current_el==b->current_el&&a->daif==b->daif;
}
static uint64_t gsv_address(unsigned logical) {
 unsigned index=logical;
 const unsigned offsets[]={0x80,0x100,0x400,0x800,0xc00},per[]={32,32,4,4,16};
 const unsigned cpu[]={0,4,8,0x14,0x1c};
 if(!index)return GMO_DIST+4;
 if(index==1)return GMO_DIST;
 index-=2;
 for(unsigned group=0;group<5;group++) {
  unsigned n=(gsv_owner.slots+per[group]-1)/per[group];
  if(index<n)return GMO_DIST+offsets[group]+4u*index;
  index-=n;
 }
 /* Sorted payload agrees with independent plan; NS ABPR is never dispatched. */
 if(index<5u-gsv_owner.view)return GMO_CPU+cpu[index];
 return 0;
}
enum gsv_state gsv_arm(unsigned view,uint32_t expected_typer,const struct gsv_callbacks *cb) {
 if(gsv_owner.active)return GSV_BUSY;
 if(gsv_owner.used)return GSV_ALREADY_ARMED;
 gsv_owner.used=1;
 if(view>1||!cb||!cb->read||!cb->context){gsv_fail(0);return gsv_owner.state;}
 gsv_owner.view=view;gsv_owner.typer=expected_typer;gsv_owner.callbacks=*cb;
 gsv_owner.slots=((expected_typer&31u)+1u)*32u;
 if(gsv_owner.slots>1020)gsv_owner.slots=1020;
 gsv_owner.count=7+2*((gsv_owner.slots+31)/32)+2*((gsv_owner.slots+3)/4)+(gsv_owner.slots+15)/16-view;
 gsv_owner.state=GSV_CLEAR;return GSV_CLEAR;
}
enum gsv_state gsv_step(unsigned blocked) {
 if(gsv_owner.active)return GSV_BUSY;
 if(blocked){if(gsv_owner.state==GSV_DONE){gsv_owner.result.valid=0;gsv_owner.state=GSV_WITHDRAWN;}return gsv_owner.state;}
 if(gsv_owner.state==GSV_CLEAR) {
  unsigned left=sizeof(gsv_owner.data)-gsv_owner.clear_offset;
  unsigned n=left<64?left:64;
  volatile unsigned char *p=(volatile unsigned char*)&gsv_owner.data+gsv_owner.clear_offset;
  for(unsigned i=0;i<n;i++)p[i]=0;
  gsv_owner.clear_offset+=n;
  if(gsv_owner.clear_offset==sizeof(gsv_owner.data))gsv_owner.state=GSV_CONTEXT_BEGIN;
 } else if(gsv_owner.state==GSV_CONTEXT_BEGIN||gsv_owner.state==GSV_CONTEXT_END) {
  unsigned end=gsv_owner.state==GSV_CONTEXT_END;
  struct gmo_context *ctx=&gsv_owner.data.context[gsv_owner.bookend][end];
  gsv_owner.active=1;int rc=gsv_owner.callbacks.context(gsv_owner.callbacks.opaque,gsv_owner.bookend,end,gsv_owner.view,ctx);gsv_owner.active=0;
  if(rc){gsv_fail(rc==1);return gsv_owner.state;}
  if(ctx->cpu||ctx->view!=gsv_owner.view||ctx->current_el<1||ctx->current_el>3){gsv_fail(0);return gsv_owner.state;}
  if(!end)gsv_owner.state=GSV_WORDS;
  else if(!gsv_context_equal(ctx,&gsv_owner.data.context[gsv_owner.bookend][0]))gsv_fail(0);
  else if(!gsv_owner.bookend){gsv_owner.bookend=1;gsv_owner.index=0;gsv_owner.state=GSV_CONTEXT_BEGIN;}
  else {gsv_owner.index=0;gsv_owner.state=GSV_COMPARE;}
 } else if(gsv_owner.state==GSV_WORDS||gsv_owner.state==GSV_TYPER_END) {
  int end=gsv_owner.state==GSV_TYPER_END;
  uint64_t address=end?GMO_DIST+4:gsv_address(gsv_owner.index);uint32_t raw=0;
  if(!address||(!end&&gsv_owner.index>=645)){gsv_fail(0);return gsv_owner.state;}
  enum gsv_role role=end?GSV_GEOMETRY_END:gsv_owner.index?GSV_PAYLOAD:GSV_GEOMETRY_BEGIN;
  gsv_owner.active=1;int rc=gsv_owner.callbacks.read(gsv_owner.callbacks.opaque,gsv_owner.bookend,role,gsv_owner.view,address,&raw);gsv_owner.active=0;
  if(rc){gsv_fail(rc==1);return gsv_owner.state;}
  if(role!=GSV_PAYLOAD&&raw!=gsv_owner.typer){gsv_fail(0);return gsv_owner.state;}
  if(end)gsv_owner.state=GSV_CONTEXT_END;
  else {gsv_owner.data.words[gsv_owner.bookend][gsv_owner.index++]=raw;if(gsv_owner.index==gsv_owner.count)gsv_owner.state=GSV_TYPER_END;}
 } else if(gsv_owner.state==GSV_COMPARE) {
  if(!gsv_context_equal(&gsv_owner.data.context[0][0],&gsv_owner.data.context[1][0])||gsv_owner.data.words[0][gsv_owner.index]!=gsv_owner.data.words[1][gsv_owner.index])gsv_fail(0);
  else if(++gsv_owner.index==gsv_owner.count){
   gsv_owner.result=(struct gsv_result){1,gsv_owner.view,gsv_owner.count,1,0,0,0,gsv_owner.data.words[0]};gsv_owner.state=GSV_DONE;
  }
 }
 return gsv_owner.state;
}
const struct gsv_result *gsv_peek(unsigned blocked) {
 if(gsv_owner.active)return NULL;
 if(blocked&&gsv_owner.state==GSV_DONE){gsv_owner.result.valid=0;gsv_owner.state=GSV_WITHDRAWN;}
 return gsv_owner.state==GSV_DONE&&gsv_owner.result.valid?&gsv_owner.result:NULL;
}
#else
enum gsv_state gsv_arm(unsigned view,uint32_t typer,const struct gsv_callbacks *cb) {(void)view;(void)typer;(void)cb;return GSV_DISABLED;}
enum gsv_state gsv_step(unsigned blocked) {(void)blocked;return GSV_DISABLED;}
const struct gsv_result *gsv_peek(unsigned blocked) {(void)blocked;return NULL;}
#endif
