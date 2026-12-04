/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_OBSERVER_CURSOR_MOCK_H
#define GIC_OBSERVER_CURSOR_MOCK_H
#include "gic_observer_mock.h"
/* Isolated MOCK ONLY. Caller owns static zero-initialized storage exclusively.
 * Ordinary foreground calls only: active is a recursion guard, not an IRQ lock.
 * No backend, network hook, timeout or bank authentication is provided.
 * Result staging is private to the owner; inspect it only through publish.
 */
enum goc_phase { GOC_NEW, GOC_CLEAR, GOC_CONTEXT, GOC_READ,
                 GOC_DONE, GOC_FAULT, GOC_DISABLED, GOC_BUSY };
struct goc_cursor {
 struct gmo_result staging;
 struct gmo_callbacks callbacks;
 enum goc_phase phase;
 unsigned active,view,slots,total,clear_offset;
};
#define GOC_CLEAR_BUDGET 64u
static inline enum goc_phase goc_arm(struct goc_cursor *c,const struct gmo_callbacks *cb)
{
 if(!c)return GOC_FAULT;
 if(c->active)return GOC_BUSY;
 if(c->phase!=GOC_NEW)return c->phase; /* no rearm/reset API */
#ifndef GOC_ENABLE_MOCK_ONLY
 (void)cb;c->phase=GOC_DISABLED;return c->phase;
#else
 if(!cb || !cb->context || !cb->read){c->phase=GOC_FAULT;return c->phase;}
 c->callbacks=*cb;c->phase=GOC_CLEAR;return c->phase;
#endif
}
#ifdef GOC_ENABLE_MOCK_ONLY
static inline void goc_fault(struct goc_cursor *c,enum gmo_status status)
{
 c->staging.valid=0;c->staging.status=status;c->phase=GOC_FAULT;
 /* Staging bytes remain private, never published; no unbounded error clear. */
}
static inline uint64_t goc_address(unsigned index,unsigned slots)
{
 const unsigned cpu[]={0,4,8,0x1c,0x14};
 const unsigned offset[]={0x100,0x80,0x400,0x800,0xc00};
 const unsigned perword[]={32,32,4,4,16};
 if(index==0)return GMO_DIST+4;
 if(index<=5)return GMO_CPU+cpu[index-1];
 if(index==6)return GMO_DIST;
 index-=7;
 for(unsigned group=0;group<5;group++) {
  unsigned n=(slots+perword[group]-1)/perword[group];
  if(index<n)return GMO_DIST+offset[group]+4u*index;
  index-=n;
 }
 return 0;
}
#endif
static inline enum goc_phase goc_step(struct goc_cursor *c,unsigned worker_blocked)
{
 if(!c)return GOC_FAULT;
 if(c->active)return GOC_BUSY;
#ifndef GOC_ENABLE_MOCK_ONLY
 (void)worker_blocked;return c->phase;
#else
 if(worker_blocked){c->staging.valid=0;return c->phase;}
 if(c->phase==GOC_CLEAR) {
  unsigned left=sizeof(c->staging)-c->clear_offset;
  unsigned n=left<GOC_CLEAR_BUDGET?left:GOC_CLEAR_BUDGET;
  memset((unsigned char*)&c->staging+c->clear_offset,0,n);
  c->clear_offset+=n;
  if(c->clear_offset==sizeof(c->staging))c->phase=GOC_CONTEXT;
 } else if(c->phase==GOC_CONTEXT || c->phase==GOC_READ) {
  struct gmo_bank *bank=&c->staging.banks[c->view];
  int rc;c->active=1;
  if(c->phase==GOC_CONTEXT) {
   rc=c->callbacks.context(c->callbacks.opaque,c->view,&bank->context);
   c->active=0;
   if(rc)goc_fault(c,rc==1?GMO_INCOMPLETE:GMO_READ_ERROR);
   else if(bank->context.view!=c->view || bank->context.cpu || bank->context.current_el<1 || bank->context.current_el>3)goc_fault(c,GMO_INVALID);
   else c->phase=GOC_READ;
  } else {
   unsigned index=bank->count;uint32_t word=0;
   uint64_t address=goc_address(index,c->slots);
   if(!address || index>=GMO_MAX_WORDS){c->active=0;goc_fault(c,GMO_INVALID);return c->phase;}
   rc=c->callbacks.read(c->callbacks.opaque,c->view,address,&word);
   c->active=0;
   if(rc){goc_fault(c,rc==1?GMO_INCOMPLETE:GMO_READ_ERROR);return c->phase;}
   if((index==2 || index==5)?word>255u:(index==3 || index==4)?word>7u:0){goc_fault(c,GMO_INVALID);return c->phase;}
   if(index==0) {
    c->slots=((word&31u)+1u)*32u;if(c->slots>1020)c->slots=1020;
    if(c->view && (word&31u)!=(c->staging.banks[0].words[0]&31u)){goc_fault(c,GMO_INVALID);return c->phase;}
    c->total=7+2*((c->slots+31)/32)+2*((c->slots+3)/4)+(c->slots+15)/16;
   }
   if(c->slots==1020 && address==GMO_DIST+0x17c && (word>>28)){goc_fault(c,GMO_INVALID);return c->phase;}
   bank->words[bank->count++]=word;
   if(bank->count==c->total) {
    if(c->view==0){c->view=1;c->phase=GOC_CONTEXT;}
    else {c->staging.status=GMO_COMPLETE_SYNTHETIC;c->staging.valid=1;c->phase=GOC_DONE;}
   }
  }
 }
 return c->phase;
#endif
}
static inline const struct gmo_result *goc_publish(struct goc_cursor *c,unsigned worker_blocked)
{
 if(!c || c->active)return NULL;
 if(worker_blocked)c->staging.valid=0; /* permanent withdrawal, no auto-rearm */
 return c->phase==GOC_DONE && c->staging.valid?&c->staging:NULL;
}
#endif
