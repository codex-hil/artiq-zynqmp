/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_frame_proposal_ram.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(int argc,char **argv) {
 if(argc==1){printf("%zu %zu %zu %zu %zu %zu %zu %zu %zu\n",sizeof(struct gfp_input),sizeof(struct gfp_binding),sizeof(struct gfp_event),sizeof(struct gfv_banked),offsetof(struct gfp_input,raw),offsetof(struct gfp_input,layout),offsetof(struct gfp_input,raw_size),offsetof(struct gfp_input,saved_sp),offsetof(struct gfp_input,banked_present));return 0;}
 assert(argc==2);FILE *file=fopen(argv[1],"rb");assert(file);
 struct gfp_input in,before;struct gfp_result out;unsigned count=0;
 while(fread(&in,sizeof in,1,file)==1) {
  memcpy(&before,&in,sizeof in);struct gfp_state state={0};memset(&out,0xa5,sizeof out);
  enum gfp_status status=gfp_evaluate(&state,sizeof state,&in,sizeof in,&out,sizeof out);
#if defined(GFP_ENABLE_RAM_ONLY) && GFP_ENABLE_RAM_ONLY
  assert(status==GFP_DELEGATE||status==GFP_PROPOSAL);assert(state.used==1);
  assert(!out.hardware_admitted&&!out.runtime_admitted&&!out.physical_complete&&!out.recovery_performed&&!out.handler_installed);
  if(status==GFP_DELEGATE)assert(!out.target_known&&!out.target);
  else assert(out.target_known&&out.target==in.binding.recovery);
  printf("%u %llu\n",status==GFP_PROPOSAL,(unsigned long long)out.target);
  assert(gfp_evaluate(&state,sizeof state,&in,sizeof in,&out,sizeof out)==GFP_CONSUMED&&!out.target_known&&!out.target);
#else
  assert(status==GFP_DISABLED&&state.used==0);
  const unsigned char *p=(const unsigned char*)&out;for(size_t i=0;i<sizeof out;i++)assert(p[i]==0xa5);
  puts("0 0");
#endif
  assert(!memcmp(&before,&in,sizeof in));count++;
 }
 assert(!ferror(file)&&feof(file)&&!fclose(file)&&count);
#if defined(GFP_ENABLE_RAM_ONLY) && GFP_ENABLE_RAM_ONLY
 struct gfp_state state={0},old=state;struct gfp_result original;memset(&out,0x5a,sizeof out);original=out;
 assert(gfp_evaluate(&state,sizeof state,&in,sizeof in-1,&out,sizeof out)==GFP_INVALID);
 assert(!memcmp(&state,&old,sizeof state)&&!memcmp(&out,&original,sizeof out));
 assert(gfp_evaluate((struct gfp_state*)&in,sizeof state,&in,sizeof in,&out,sizeof out)==GFP_INVALID&&!memcmp(&before,&in,sizeof in));
 assert(gfp_evaluate(&state,sizeof state,&in,sizeof in,(struct gfp_result*)&in,sizeof out)==GFP_INVALID&&!memcmp(&before,&in,sizeof in));
#endif
 return 0;
}
