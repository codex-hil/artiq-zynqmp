/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_capture_record_ram.h"
#if defined(GCR_ENABLE_RAM_ONLY) && GCR_ENABLE_RAM_ONLY
static int extent(const void *p,size_t n,uintptr_t *end) {
 if(!p||n>UINTPTR_MAX-(uintptr_t)p)return 0;
 *end=(uintptr_t)p+n;return 1;
}
static int overlap(const void *a,uintptr_t ae,const void *b,uintptr_t be) {return (uintptr_t)a<be&&(uintptr_t)b<ae;}
enum gcr_status gcr_build(struct gcr_record *out,size_t os,const uint8_t *raw,size_t n,const struct gcr_raw_context *context,size_t cs,unsigned source) {
 uintptr_t oe,re,ce;
 if(os<sizeof(*out)||(uintptr_t)out%_Alignof(struct gcr_record)||!extent(out,sizeof(*out),&oe))return GCR_INVALID;
 if(n!=176||cs!=sizeof(*context)||(uintptr_t)context%_Alignof(struct gcr_raw_context)||!extent(raw,176,&re)||!extent(context,sizeof(*context),&ce))return GCR_INVALID;
 if(overlap(out,oe,raw,re)||overlap(out,oe,context,ce))return GCR_OVERLAP;
 if(source!=GCR_SYNTHETIC_DECLARATION&&source!=GCR_UNVERIFIED_DECLARATION)return GCR_INVALID;
 for(unsigned i=0;i<176;i++)out->saved[i]=raw[i];
 out->context=*context;
 for(unsigned i=0;i<32;i++)out->image_sha256[i]=0;
 out->request_id=0;out->schema=1;out->frame_bytes=176;out->context_bytes=sizeof(*context);out->source_kind=source;
 out->image_known=out->security_view_known=out->request_known=out->cpu_known=out->far_valid_known=0;
 out->hardware_admitted=out->runtime_admitted=out->physical_complete=out->recovery_performed=out->handler_installed=0;
 return GCR_COPIED_UNVERIFIED;
}
#else
enum gcr_status gcr_build(struct gcr_record *out,size_t os,const uint8_t *raw,size_t n,const struct gcr_raw_context *context,size_t cs,unsigned source) {
 (void)out;(void)os;(void)raw;(void)n;(void)context;(void)cs;(void)source;return GCR_DISABLED;
}
#endif
