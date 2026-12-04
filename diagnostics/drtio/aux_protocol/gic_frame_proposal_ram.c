/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_frame_proposal_ram.h"
#if defined(GFP_ENABLE_RAM_ONLY) && GFP_ENABLE_RAM_ONLY
static int extent(const void *p,size_t n,uintptr_t *end) {
 if(!p||n>UINTPTR_MAX-(uintptr_t)p)return 0;
 *end=(uintptr_t)p+n;return 1;
}
static int overlap(const void *a,uintptr_t ae,const void *b,uintptr_t be) {return (uintptr_t)a<be&&(uintptr_t)b<ae;}
static int same(const uint8_t *a,const uint8_t *b) {for(unsigned i=0;i<32;i++)if(a[i]!=b[i])return 0;return 1;}
static uint32_t word(const uint8_t *p) {return (uint32_t)p[0]|(uint32_t)p[1]<<8|(uint32_t)p[2]<<16|(uint32_t)p[3]<<24;}
static int binding_ok(const struct gfp_binding *b) {
 static const uint32_t words[]={0xaa0003e2,0xd2800081,0xf2bf2021,0xb9400020,0xb9000040,0x52800000,0xd65f03c0,0x52800040,0xd65f03c0};
 for(unsigned i=0;i<9;i++)if(word(b->text+4*i)!=words[i])return 0;
 return same(b->code_image,b->fault_image)&&b->entry&&!(b->entry&3)&&b->entry<=UINT64_MAX-36
  &&b->load==b->entry+12&&b->recovery==b->entry+28&&b->end==b->entry+36
  &&b->request&&b->cpu==0&&b->view<=1&&b->current_el==3&&b->instruction==0xb9400020
  &&b->fault_load==b->load&&b->fault_recovery==b->recovery&&b->address==UINT64_C(0xf9010004)&&b->esr==UINT64_C(0x96000010)
  &&b->output&&!(b->output&3)&&b->output<=UINT64_MAX-4&&b->ram_begin<=b->output&&b->output+4<=b->ram_end
  &&b->text_begin<=b->caller&&b->caller<b->text_end&&!(b->caller&3)
  &&!(b->entry<=b->caller&&b->caller<b->end)
  &&!(b->ram_begin<b->end&&b->entry<b->ram_end)
  &&!(b->ram_begin<UINT64_C(0xf9200000)&&UINT64_C(0xf9000000)<b->ram_end);
}
enum gfp_status gfp_evaluate(struct gfp_state *state,size_t ss,const struct gfp_input *in,size_t is,struct gfp_result *out,size_t os) {
 uintptr_t se,ie,oe;
 if(ss!=sizeof(*state)||is!=sizeof(*in)||os<sizeof(*out)
  ||(uintptr_t)state%_Alignof(struct gfp_state)||(uintptr_t)in%_Alignof(struct gfp_input)||(uintptr_t)out%_Alignof(struct gfp_result)
  ||!extent(state,sizeof(*state),&se)||!extent(in,sizeof(*in),&ie)||!extent(out,sizeof(*out),&oe))return GFP_INVALID;
 if(overlap(state,se,in,ie)||overlap(state,se,out,oe)||overlap(in,ie,out,oe))return GFP_INVALID;
 out->target=0;out->target_known=0;out->hardware_admitted=out->runtime_admitted=out->physical_complete=out->recovery_performed=out->handler_installed=0;
 if(state->used)return GFP_CONSUMED;
 state->used=1;
 const struct gfp_binding *b=&in->binding;const struct gfp_event *e=&in->event;const struct gfv_banked *c=&in->banked;
 if(!binding_ok(b)||in->banked_present!=1)return GFP_DELEGATE;
 struct gfv_view v;
 if(gfv_decode(&v,sizeof(v),in->raw,in->raw_size,in->saved_sp,c,sizeof(*c),in->layout,in->layout_size)!=GFV_WITH_BANKED)return GFP_DELEGATE;
 if(!v.banked_known||!v.interrupted_sp_known||!same(c->image_sha256,b->code_image)||c->cpu!=b->cpu||c->view!=b->view
  ||v.elr!=b->load||v.slots[21]!=b->address||v.slots[18]!=b->output||v.slots[1]!=b->caller)return GFP_DELEGATE;
 if(!same(e->image,b->fault_image)||e->request!=b->request||e->cpu!=b->cpu||e->view!=b->view||e->current_el!=b->current_el||e->handler_el!=3
  ||e->kind!=0||e->pc!=b->fault_load||e->far!=b->address||e->instruction!=b->instruction||e->esr!=b->esr
  ||e->active!=1||e->nested!=0||e->recoverable!=1)return GFP_DELEGATE;
 out->target=b->recovery;out->target_known=1;return GFP_PROPOSAL;
}
#else
enum gfp_status gfp_evaluate(struct gfp_state *state,size_t ss,const struct gfp_input *in,size_t is,struct gfp_result *out,size_t os) {
 (void)state;(void)ss;(void)in;(void)is;(void)out;(void)os;return GFP_DISABLED;
}
#endif
