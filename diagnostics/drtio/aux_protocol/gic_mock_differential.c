/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Test harness only: ordinary host callbacks and stdout, no device backend. */
#define GMO_ENABLE_MOCK_ONLY
#include "gic_observer_mock.h"
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
static unsigned typer,seed,phase,changed_view,changed_index,counts[2];
static uint32_t values[2][GMO_MAX_WORDS];
static uint64_t addresses[2][GMO_MAX_WORDS];
static struct gmo_result samples[2]; /* Avoid large automatic result frames. */
static int context(void *unused,unsigned view,struct gmo_context *out) {
 (void)unused;out->view=view;out->cpu=0;out->current_el=3;
 out->daif=(uint64_t)seed<<8;
 return 0;
}
static int read_word(void *unused,unsigned view,uint64_t address,uint32_t *out) {
 (void)unused;
 uint32_t value=(uint32_t)address ^ (seed*UINT32_C(0x9e3779b9)) ^ (view*UINT32_C(0x10204081));
 if(address==GMO_DIST+4)value=typer;
 if(address==GMO_CPU+4 || address==GMO_CPU+0x14)value&=255;
 if(address==GMO_CPU+8 || address==GMO_CPU+0x1c)value&=7;
 if(typer==31 && address==GMO_DIST+0x17c)value&=UINT32_C(0x0fffffff);
 unsigned index=counts[view]++;
 assert(index<GMO_MAX_WORDS);
 if(phase==1 && view==changed_view && index==changed_index)value^=1;
 addresses[view][index]=address;values[view][index]=value;*out=value;
 return 0;
}
int main(int argc,char **argv) {
 if(argc!=5)return 64;
 typer=(unsigned)strtoul(argv[1],0,0);seed=(unsigned)strtoul(argv[2],0,0);
 changed_view=(unsigned)strtoul(argv[3],0,0);changed_index=(unsigned)strtoul(argv[4],0,0);
 if(typer>31 || seed>255)return 64;
 struct gmo_callbacks cb={context,read_word,0};
 for(phase=0;phase<2;phase++) {
  counts[0]=counts[1]=0;
  enum gmo_status status=gmo_observe(&samples[phase],sizeof(samples[phase]),&cb);
  printf("STATUS %u %u\n",phase,(unsigned)status);
  if(status!=GMO_COMPLETE_SYNTHETIC)return 3;
  for(unsigned view=0;view<2;view++) {
   struct gmo_bank *bank=&samples[phase].banks[view];
   assert(bank->count==counts[view]);
   printf("CONTEXT %u %u %u %u %llu\n",phase,view,bank->context.cpu,bank->context.current_el,(unsigned long long)bank->context.daif);
   for(unsigned i=0;i<bank->count;i++) {
    assert(bank->words[i]==values[view][i]);
    printf("WORD %u %u %llu %u\n",phase,view,(unsigned long long)addresses[view][i],bank->words[i]);
   }
  }
 }
 /* Test-only comparison: result storage is cleared before each sample. */
 return memcmp(samples[0].banks,samples[1].banks,sizeof(samples[0].banks))?2:0;
}
