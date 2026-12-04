/* SPDX-License-Identifier: MIT */
/* Private-name synthetic wrapper + owned RAM record integration ONLY. */
#include "gic_record_diagnostic_ram.h"
#include <stdint.h>
#include <stddef.h>
uint64_t gct_seed;
const uint64_t *gct_expected_area;
static unsigned captured,prior,poisoned,ready,kind,refuse,diagnostic_ready;
static struct grd_view diagnostic;
static uint8_t diagnostic_before[sizeof diagnostic];
static enum gcr_status status;
static struct gcr_record owned;
static uint8_t before[sizeof owned];
extern unsigned gct_exercise(uint64_t);
extern const unsigned char gct_return[];
extern void gct_fail(void);
static void check(int ok){if(!ok)gct_fail();}
static void words_unchanged(const uint64_t *area){for(unsigned i=0;i<22;i++)check(area[i]==(gct_seed^i));}
static void record_check(void) {
 if(!ready){const uint8_t *p=(const uint8_t*)&owned;for(size_t i=0;i<sizeof owned;i++)check(p[i]==before[i]);return;}
 check(status==GCR_COPIED_UNVERIFIED);
 for(unsigned i=0;i<176;i++)check(owned.saved[i]==(uint8_t)((gct_seed^(i/8))>>(8*(i%8))));
 check(owned.context.elr==0x1000c&&owned.context.spsr==0x3cd&&owned.context.esr==0x96000010&&owned.context.far==0xf9010004);
 check(owned.context.mpidr==0x80000000&&owned.context.current_el_raw==12&&owned.context.handler_daif==0x3c0);
 check(owned.schema==1&&owned.frame_bytes==176&&owned.context_bytes==56&&owned.source_kind==kind);
 for(unsigned i=0;i<32;i++)check(!owned.image_sha256[i]);
 check(!owned.request_id&&!owned.image_known&&!owned.security_view_known&&!owned.request_known&&!owned.cpu_known&&!owned.far_valid_known);
 check(!owned.hardware_admitted&&!owned.runtime_admitted&&!owned.physical_complete&&!owned.recovery_performed&&!owned.handler_installed);
}
static void diagnostic_check(void) {
 if(!diagnostic_ready){const uint8_t *p=(const uint8_t*)&diagnostic;for(size_t i=0;i<sizeof diagnostic;i++)check(p[i]==diagnostic_before[i]);return;}
 for(unsigned i=0;i<22;i++)check(diagnostic.slots[i]==(gct_seed^i));
 check(diagnostic.unverified_context.elr==0x1000c&&diagnostic.unverified_context.spsr==0x3cd&&diagnostic.unverified_context.esr==0x96000010&&diagnostic.unverified_context.far==0xf9010004);
 check(diagnostic.unverified_context.mpidr==0x80000000&&diagnostic.unverified_context.current_el_raw==12&&diagnostic.unverified_context.handler_daif==0x3c0);
 check(!diagnostic.saved_sp&&!diagnostic.interrupted_sp&&!diagnostic.saved_sp_known&&!diagnostic.interrupted_sp_known&&!diagnostic.banked_known);
 check(!diagnostic.hardware_admitted&&!diagnostic.runtime_admitted&&!diagnostic.physical_complete&&!diagnostic.recovery_performed&&!diagnostic.handler_installed);
}
static void diagnostic_copy(void) {
 const uint8_t *p=(const uint8_t*)&diagnostic;for(size_t i=0;i<sizeof diagnostic;i++)diagnostic_before[i]=p[i];
 enum grd_status result=grd_decode(&diagnostic,sizeof diagnostic,&owned,sizeof owned,status);
#if defined(GRD_ENABLE_RAM_ONLY) && GRD_ENABLE_RAM_ONLY
 check(result==(ready?GRD_DIAGNOSTIC_ONLY:GRD_INVALID));diagnostic_ready=ready;
#else
 check(result==GRD_DISABLED);diagnostic_ready=0;
#endif
#ifdef GCT_BAD_DIAGNOSTIC
 if(diagnostic_ready)diagnostic.slots[0]^=1;
#endif
 diagnostic_check();
}
void gct_validate_args(const uint64_t *area,uint64_t elr,uint64_t spsr,uint64_t esr,uint64_t far,uint64_t mpidr,uint64_t current_el_raw,uint64_t handler_daif) {
 check(area==gct_expected_area&&!((uintptr_t)area&15));
 check(elr==0x1000c&&spsr==0x3cd&&esr==0x96000010&&far==0xf9010004&&mpidr==0x80000000&&current_el_raw==12&&handler_daif==0x3c0);
 check(!captured&&!prior&&!poisoned&&!ready);check(area[-2]==0x2929&&area[-1]==(uintptr_t)gct_return);words_unchanged(area);
 const uint8_t *p=(const uint8_t*)&owned;for(size_t i=0;i<sizeof owned;i++)before[i]=p[i];
 struct gcr_raw_context context={elr,spsr,esr,far,mpidr,current_el_raw,handler_daif};
 status=gcr_build(&owned,sizeof owned,(const uint8_t*)area,refuse?175:176,&context,sizeof context,kind);
#if defined(GCR_ENABLE_RAM_ONLY) && GCR_ENABLE_RAM_ONLY
 check(status==(refuse?GCR_INVALID:GCR_COPIED_UNVERIFIED));ready=!refuse;
#else
 check(status==GCR_DISABLED);
#endif
 /* Borrowed scalar context ends here; the record must already own all values. */
 volatile uint8_t *q=(volatile uint8_t*)&context;for(size_t i=0;i<sizeof context;i++)q[i]=0;
#ifdef GCT_BAD_OWNED
 if(ready)owned.saved[0]^=1;
#endif
 record_check();diagnostic_copy();words_unchanged(area);captured=1;
}
void gct_synthetic_prior(void) {check(captured==1&&!prior&&!poisoned);words_unchanged(gct_expected_area);record_check();diagnostic_check();prior=1;}
void gct_poison_seen(void) {
 check(captured==1&&prior==1&&!poisoned);
 for(unsigned i=0;i<22;i++)check(gct_expected_area[i]==0xdead);
 record_check();diagnostic_check();poisoned=1;
}
int main(void) {
#ifdef GCT_FORCE_FAILURE
 check(0);
#endif
 volatile uint8_t *p=(volatile uint8_t*)&owned;for(size_t i=0;i<sizeof owned;i++)p[i]=0xa5;
 volatile uint8_t *z=(volatile uint8_t*)&diagnostic;for(size_t i=0;i<sizeof diagnostic;i++)z[i]=0xa5;
 for(unsigned i=0;i<64;i++) {
  captured=prior=poisoned=ready=diagnostic_ready=0;kind=1+(i&1);refuse=0;
#ifdef GCT_RECORD_REFUSAL
  refuse=1;
#endif
#ifdef GCT_ALTERNATING_REFUSAL
  refuse=i&1;
#endif
  check(!gct_exercise(UINT64_C(0x123456789abcdef0)^(UINT64_C(0x102040810204081)*i)));
  check(captured==1&&prior==1&&poisoned==1);
  /* No borrowed pointer is read after the synthetic caller has returned. */
  record_check();diagnostic_check();
  /* Intermediate record lifetime ends; independent diagnostic must survive. */
  volatile uint8_t *q=(volatile uint8_t*)&owned;for(size_t j=0;j<sizeof owned;j++)q[j]=0xde;
  diagnostic_check();
 }
 static const char message[]="GCT_DIAGNOSTIC_CHAIN_PASS64\n";
 register long x0 __asm__("x0")=1;register const char *x1 __asm__("x1")=message;
 register long x2 __asm__("x2")=sizeof message-1;register long x8 __asm__("x8")=64;
 __asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x2),"r"(x8):"memory","cc");
 check(x0==sizeof message-1);return 0;
}
