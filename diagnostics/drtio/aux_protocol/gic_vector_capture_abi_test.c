/* SPDX-License-Identifier: MIT */
/* RAM-only ABI checker. No production hook implementation or captured state. */
#include <stdint.h>
#include <stddef.h>
uint64_t gct_seed;
const uint64_t *gct_expected_area;
static unsigned captured,prior;
extern unsigned gct_exercise(uint64_t);
extern const unsigned char gct_return[];
extern void gct_fail(void);
static void check(int ok){if(!ok)gct_fail();}
static void words_unchanged(const uint64_t *area){for(unsigned i=0;i<22;i++)check(area[i]==(gct_seed^i));}
void gct_validate_args(const uint64_t *area,uint64_t elr,uint64_t spsr,uint64_t esr,uint64_t far,uint64_t mpidr,uint64_t current_el_raw,uint64_t handler_daif) {
 check(area==gct_expected_area&&!((uintptr_t)area&15));
 check(elr==UINT64_C(0x1000c)&&spsr==UINT64_C(0x3cd)&&esr==UINT64_C(0x96000010)&&far==UINT64_C(0xf9010004));
 check(mpidr==UINT64_C(0x80000000)&&current_el_raw==12&&handler_daif==UINT64_C(0x3c0));
 check(!captured&&!prior);check(area[-2]==UINT64_C(0x2929)&&area[-1]==(uintptr_t)gct_return);
 words_unchanged(area);captured=1;
}
void gct_synthetic_prior(void) {check(captured==1&&!prior);words_unchanged(gct_expected_area);prior=1;}
int main(void) {
#ifdef GCT_FORCE_FAILURE
 check(0);
#endif
 for(unsigned i=0;i<64;i++){captured=prior=0;check(!gct_exercise(UINT64_C(0x123456789abcdef0)^(UINT64_C(0x102040810204081)*i)));check(captured==1&&prior==1);}
 static const char message[]="GCT_SYNTHETIC_ABI_PASS64\n";
 register long x0 __asm__("x0")=1;register const char *x1 __asm__("x1")=message;
 register long x2 __asm__("x2")=sizeof message-1;register long x8 __asm__("x8")=64;
 __asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x2),"r"(x8):"memory","cc");
 check(x0==sizeof message-1);return 0;
}
