/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_frame_proposal_ram.h"
#include "gic_frame_proposal_a53_support.h"
static struct gfp_input input,before; /* test packet storage, not module state */
const uint32_t gfp_test_layout[]={sizeof(struct gfp_input),sizeof(struct gfp_binding),sizeof(struct gfp_event),sizeof(struct gfv_banked),offsetof(struct gfp_input,raw),offsetof(struct gfp_input,layout),offsetof(struct gfp_input,raw_size),offsetof(struct gfp_input,saved_sp),offsetof(struct gfp_input,banked_present),sizeof(struct gfp_result),sizeof(struct gfp_state)};
int main(void) {
#ifdef GFP_FORCE_FAILURE
 assert(0);
#endif
 unsigned count=0;
 while(gfp_test_read(&input,sizeof input)) {
  assert(count++<20000);memcpy(&before,&input,sizeof input);
  struct gfp_state state={0};struct gfp_result out;memset(&out,0xa5,sizeof out);
  enum gfp_status status=gfp_evaluate(&state,sizeof state,&input,sizeof input,&out,sizeof out);
#if defined(GFP_ENABLE_RAM_ONLY) && GFP_ENABLE_RAM_ONLY
  assert(status==GFP_DELEGATE||status==GFP_PROPOSAL);assert(state.used==1);
  assert(!out.hardware_admitted&&!out.runtime_admitted&&!out.physical_complete&&!out.recovery_performed&&!out.handler_installed);
  if(status==GFP_DELEGATE)assert(!out.target_known&&!out.target);
  else assert(out.target_known&&out.target==input.binding.recovery);
  gfp_test_emit(status==GFP_PROPOSAL,out.target);
  assert(gfp_evaluate(&state,sizeof state,&input,sizeof input,&out,sizeof out)==GFP_CONSUMED&&!out.target_known&&!out.target);
#else
  assert(status==GFP_DISABLED&&state.used==0);
  const unsigned char *p=(const unsigned char*)&out;for(size_t i=0;i<sizeof out;i++)assert(p[i]==0xa5);
  gfp_test_emit(0,0);
#endif
  assert(!memcmp(&before,&input,sizeof input));
 }
#if defined(GFP_ENABLE_RAM_ONLY) && GFP_ENABLE_RAM_ONLY
 struct gfp_state state={0},old=state;struct gfp_result out,original;memset(&out,0x5a,sizeof out);memcpy(&original,&out,sizeof out);
 assert(gfp_evaluate(&state,sizeof state,&input,sizeof input-1,&out,sizeof out)==GFP_INVALID);
 assert(!memcmp(&state,&old,sizeof state)&&!memcmp(&out,&original,sizeof out));
 assert(gfp_evaluate((struct gfp_state*)&input,sizeof state,&input,sizeof input,&out,sizeof out)==GFP_INVALID&&!memcmp(&before,&input,sizeof input));
 assert(gfp_evaluate(&state,sizeof state,&input,sizeof input,(struct gfp_result*)&input,sizeof out)==GFP_INVALID&&!memcmp(&before,&input,sizeof input));
#else
 assert(gfp_evaluate((struct gfp_state*)1,0,(const struct gfp_input*)1,0,(struct gfp_result*)1,0)==GFP_DISABLED);
#endif
 gfp_test_done(count);return 0;
}
