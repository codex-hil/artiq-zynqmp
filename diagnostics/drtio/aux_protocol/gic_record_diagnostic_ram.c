/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_record_diagnostic_ram.h"
#if defined(GRD_ENABLE_RAM_ONLY) && GRD_ENABLE_RAM_ONLY
static int extent(const void *p,size_t n,uintptr_t *end) {
 if(!p||n>UINTPTR_MAX-(uintptr_t)p)return 0;
 *end=(uintptr_t)p+n;return 1;
}
enum grd_status grd_decode(struct grd_view *out,size_t os,const struct gcr_record *in,size_t is,enum gcr_status current) {
 uintptr_t oe,ie;
 if(os<sizeof(*out)||(uintptr_t)out%_Alignof(struct grd_view)||!extent(out,sizeof(*out),&oe))return GRD_INVALID;
 if(is!=sizeof(*in)||(uintptr_t)in%_Alignof(struct gcr_record)||!extent(in,sizeof(*in),&ie))return GRD_INVALID;
 if((uintptr_t)out<ie&&(uintptr_t)in<oe)return GRD_OVERLAP;
 if(current!=GCR_COPIED_UNVERIFIED)return GRD_INVALID;
 if(in->schema!=1||in->frame_bytes!=176||in->context_bytes!=56||(in->source_kind!=1&&in->source_kind!=2))return GRD_INVALID;
 if(in->request_id||in->image_known||in->security_view_known||in->request_known||in->cpu_known||in->far_valid_known||in->hardware_admitted||in->runtime_admitted||in->physical_complete||in->recovery_performed||in->handler_installed)return GRD_INVALID;
 for(unsigned i=0;i<32;i++)if(in->image_sha256[i])return GRD_INVALID;
 for(unsigned i=0;i<22;i++) {
  uint64_t v=0;for(unsigned j=0;j<8;j++)v|=(uint64_t)in->saved[8*i+j]<<(8*j);
  out->slots[i]=v;
 }
 out->unverified_context=in->context;
 out->saved_sp=out->interrupted_sp=0;
 out->saved_sp_known=out->interrupted_sp_known=out->banked_known=0;
 out->hardware_admitted=out->runtime_admitted=out->physical_complete=out->recovery_performed=out->handler_installed=0;
 return GRD_DIAGNOSTIC_ONLY;
}
#else
enum grd_status grd_decode(struct grd_view *out,size_t os,const struct gcr_record *in,size_t is,enum gcr_status current) {
 (void)out;(void)os;(void)in;(void)is;(void)current;return GRD_DISABLED;
}
#endif
