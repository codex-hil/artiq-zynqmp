/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_frame_view_ram.h"
#if defined(GFV_ENABLE_RAM_ONLY) && GFV_ENABLE_RAM_ONLY
static int extent(const void *p,size_t n,uintptr_t *end) {
 uintptr_t start=(uintptr_t)p;
 if(!p||n>UINTPTR_MAX-start)return 0;
 *end=start+n;return 1;
}
static int overlaps(const void *a,uintptr_t ae,const void *b,uintptr_t be) {
 return (uintptr_t)a<be&&(uintptr_t)b<ae;
}
static uint64_t little_word(const unsigned char *p) {
 uint64_t word=0;for(unsigned i=0;i<8;i++)word|=(uint64_t)p[i]<<(8*i);return word;
}
enum gfv_status gfv_decode(struct gfv_view *out,size_t out_size,
 const unsigned char *raw,size_t raw_size,uint64_t saved_sp,
 const struct gfv_banked *banked,size_t banked_size,const uint8_t *layout,size_t layout_size) {
 uintptr_t oe,re,ce=0,le;
 if(out_size<sizeof(*out)||(uintptr_t)out%_Alignof(struct gfv_view)||!extent(out,sizeof(*out),&oe))return GFV_INVALID;
 if(raw_size!=176||layout_size!=32||!extent(raw,176,&re)||!extent(layout,32,&le))return GFV_INVALID;
 if(banked){if(banked_size!=sizeof(*banked)||(uintptr_t)banked%_Alignof(struct gfv_banked)||!extent(banked,sizeof(*banked),&ce))return GFV_INVALID;}
 else if(banked_size)return GFV_INVALID;
 if(overlaps(out,oe,raw,re)||overlaps(out,oe,layout,le)||(banked&&overlaps(out,oe,banked,ce)))return GFV_OVERLAP;
 static const uint8_t expected[32]={0x29,0xf9,0xa6,0x4a,0xbe,0xb8,0x8a,0xb7,0x24,0xca,0x8e,0x6d,0x37,0x2d,0x5f,0x7f,0x0c,0xf5,0x10,0x80,0xe3,0x79,0x0e,0xfb,0xcf,0x10,0x40,0x20,0x1e,0x89,0x47,0xc3};
 for(unsigned i=0;i<32;i++)if(layout[i]!=expected[i])return GFV_INVALID;
 if(!saved_sp||(saved_sp&15)||saved_sp>UINT64_MAX-176)return GFV_INVALID;
 if(banked&&(banked->cpu||banked->view>1||banked->handler_el!=3||banked->same_stack_claim>1||banked->synthetic!=1))return GFV_INVALID;
 /* No output write occurs until every descriptor/metadata check succeeds. */
 for(unsigned i=0;i<22;i++)out->slots[i]=little_word(raw+8*i);
 out->saved_sp=saved_sp;out->banked_known=banked!=NULL;
 out->elr=banked?banked->elr:0;out->spsr=banked?banked->spsr:0;
 out->interrupted_sp_known=banked&&banked->same_stack_claim&&((banked->spsr&31)==13);
 out->interrupted_sp=out->interrupted_sp_known?saved_sp+176:0;
 out->hardware_admitted=out->runtime_admitted=out->physical_complete=0;
 return banked?GFV_WITH_BANKED:GFV_INTEGER_ONLY;
}
int gfv_slot_for_register(unsigned reg,unsigned *slot) {
 if(!slot||(uintptr_t)slot%_Alignof(unsigned))return 0;
 unsigned value;
 if(reg<20)value=20-2*(reg/2)+reg%2;
 else if(reg==29)value=0;
 else if(reg==30)value=1;
 else return 0;
 *slot=value;return 1;
}
#else
enum gfv_status gfv_decode(struct gfv_view *out,size_t out_size,const unsigned char *raw,size_t raw_size,
 uint64_t saved_sp,const struct gfv_banked *banked,size_t banked_size,const uint8_t *layout,size_t layout_size) {
 (void)out;(void)out_size;(void)raw;(void)raw_size;(void)saved_sp;(void)banked;(void)banked_size;(void)layout;(void)layout_size;return GFV_DISABLED;
}
int gfv_slot_for_register(unsigned reg,unsigned *slot) {(void)reg;(void)slot;return 0;}
#endif
