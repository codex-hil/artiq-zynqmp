/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_publication_ram.h"
#if defined(GPR_ENABLE_RAM_ONLY) && GPR_ENABLE_RAM_ONLY
static int extent(const void *p,size_t n,uintptr_t *end) {
 if(!p||n>UINTPTR_MAX-(uintptr_t)p)return 0;
 *end=(uintptr_t)p+n;return 1;
}
static int overlaps(const void *a,uintptr_t ae,const void *b,uintptr_t be) {return (uintptr_t)a<be&&(uintptr_t)b<ae;}
static int slot_ok(const struct gpr_slot *s,size_t n,uintptr_t *end) {return n>=sizeof(*s)&&!((uintptr_t)s%_Alignof(struct gpr_slot))&&extent(s,sizeof(*s),end);}
static int known(const struct gpr_slot *s) {return s->state<=GPR_FAILED;}
enum gpr_status gpr_begin(struct gpr_slot *s,size_t n,uint64_t owner) {
 uintptr_t end;if(!slot_ok(s,n,&end))return GPR_INVALID;
 if(!known(s))return GPR_INVALID;
 if(s->state!=GPR_EMPTY||!owner)return GPR_REFUSED;
 s->owner=owner;s->state=GPR_WRITING;return GPR_BEGUN;
}
enum gpr_status gpr_fail(struct gpr_slot *s,size_t n,uint64_t owner) {
 uintptr_t end;if(!slot_ok(s,n,&end))return GPR_INVALID;
 if(!known(s))return GPR_INVALID;
 if(s->state!=GPR_WRITING||!owner||owner!=s->owner)return GPR_REFUSED;
 s->owner=0;s->state=GPR_FAILED;return GPR_CAPTURE_FAILED;
}
enum gpr_status gpr_finish(struct gpr_slot *s,size_t n,uint64_t owner,const uint8_t *raw,size_t rn,const struct gcr_raw_context *c,size_t cn,unsigned source) {
 uintptr_t se,re,ce;
 if(!slot_ok(s,n,&se)||rn!=176||cn!=sizeof(*c)||(uintptr_t)c%_Alignof(struct gcr_raw_context)||!extent(raw,176,&re)||!extent(c,sizeof(*c),&ce))return GPR_INVALID;
 if(overlaps(s,se,raw,re)||overlaps(s,se,c,ce))return GPR_INVALID;
 if(!known(s))return GPR_INVALID;
 if(s->state!=GPR_WRITING||!owner||owner!=s->owner)return GPR_REFUSED;
 enum gcr_status status=gcr_build(&s->record,sizeof s->record,raw,rn,c,cn,source);
 s->owner=0;
 if(status!=GCR_COPIED_UNVERIFIED){s->state=GPR_FAILED;return GPR_CAPTURE_FAILED;}
 s->state=GPR_READY;return GPR_PUBLISHED_UNVERIFIED;
}
enum gpr_status gpr_take(struct gpr_slot *s,size_t n,struct grd_view *out,size_t on) {
 uintptr_t se,oe;
 if(!slot_ok(s,n,&se)||on<sizeof(*out)||(uintptr_t)out%_Alignof(struct grd_view)||!extent(out,sizeof(*out),&oe))return GPR_INVALID;
 if(overlaps(s,se,out,oe))return GPR_INVALID;
 if(!known(s))return GPR_INVALID;
 if(s->state!=GPR_READY)return GPR_REFUSED;
 enum grd_status status=grd_decode(out,on,&s->record,sizeof s->record,GCR_COPIED_UNVERIFIED);
 if(status==GRD_DISABLED)return GPR_DISABLED;
 if(status!=GRD_DIAGNOSTIC_ONLY)return GPR_INVALID;
 s->owner=0;s->state=GPR_TAKEN;return GPR_TAKEN_UNVERIFIED;
}
#else
enum gpr_status gpr_begin(struct gpr_slot *s,size_t n,uint64_t o){(void)s;(void)n;(void)o;return GPR_DISABLED;}
enum gpr_status gpr_fail(struct gpr_slot *s,size_t n,uint64_t o){(void)s;(void)n;(void)o;return GPR_DISABLED;}
enum gpr_status gpr_finish(struct gpr_slot *s,size_t n,uint64_t o,const uint8_t *r,size_t rn,const struct gcr_raw_context *c,size_t cn,unsigned source){(void)s;(void)n;(void)o;(void)r;(void)rn;(void)c;(void)cn;(void)source;return GPR_DISABLED;}
enum gpr_status gpr_take(struct gpr_slot *s,size_t n,struct grd_view *out,size_t on){(void)s;(void)n;(void)out;(void)on;return GPR_DISABLED;}
#endif
