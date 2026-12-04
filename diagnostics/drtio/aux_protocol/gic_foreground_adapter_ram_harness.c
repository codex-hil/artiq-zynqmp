/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* A53 Linux-user ONLY. Every BSP/lwIP symbol here is a RAM-only sentinel. */
#include "gic_foreground_ram_adapter.h"
#include "netif/xadapter.h"
#include "lwip/dhcp.h"
#include "xil_printf.h"
#ifndef EXPECT_COPY_HOOK
#define EXPECT_COPY_HOOK 1
#endif
#ifndef EXPECT_ADAPTER_ENABLED
#define EXPECT_ADAPTER_ENABLED 1
#endif
extern int main(void);
volatile int TcpFastTmrFlag,TcpSlowTmrFlag;
volatile int dhcp_timoutcntr;
static enum goa_status state=GOA_IDLE;
static unsigned case_id,stage,turn,callbacks,blocked,ready_seen,withdrawn,failed;
static const unsigned fail_points[]={~0u,~0u,0,1,80,295,~0u,~0u};
static void check(int ok) {
 if(!ok){register long x0 __asm__("x0")=99;register long x8 __asm__("x8")=93;__asm__ volatile("svc #0"::"r"(x0),"r"(x8):"memory");__builtin_unreachable();}
}
void *memset(void *destination,int value,size_t count) {
 check(count<=64);volatile unsigned char *p=destination;
 for(size_t i=0;i<count;i++)p[i]=(unsigned char)value;
 return destination;
}
static void finish(void) {
 if(EXPECT_COPY_HOOK&&EXPECT_ADAPTER_ENABLED) {
  check(turn==1200);
  if(case_id==7){check(!callbacks&&state==GOA_PROGRESS&&!goa_peek(0));}
  else if(case_id>=2 && case_id<=5){check((state==GOA_FAULT || state==GOA_INCOMPLETE) && !goa_peek(0));check(failed);}
  else if(case_id==6 || case_id==1){check(ready_seen&&withdrawn&&!goa_peek(0));}
  else {check(state==GOA_READY && goa_peek(0));check(ready_seen);}
 } else check(!callbacks);
 static const char message[]="GIC_FOREGROUND_RAM_PASS\n";
 register long x0 __asm__("x0")=1;register const char *x1 __asm__("x1")=message;
 register long x2 __asm__("x2")=sizeof(message)-1;register long x8 __asm__("x8")=64;
 __asm__ volatile("svc #0"::"r"(x0),"r"(x1),"r"(x2),"r"(x8):"memory");
 x0=0;x8=93;__asm__ volatile("svc #0"::"r"(x0),"r"(x8):"memory");__builtin_unreachable();
}
static int callback_entry(void) {
 check(stage==5&&!blocked);
 check(goa_poll(0)==GOA_BUSY);check(goa_arm(NULL)==GOA_BUSY);check(!goa_peek(0));
 if(callbacks++==fail_points[case_id]){failed=1;return case_id==2?1:2;}
 return 0;
}
static int context(void *unused,unsigned view,struct gmo_context *out) {
 (void)unused;int rc=callback_entry();if(rc)return rc;
 *out=(struct gmo_context){view,0,3,0};return 0;
}
static int read_word(void *unused,unsigned view,uint64_t address,uint32_t *out) {
 (void)unused;int rc=callback_entry();if(rc)return rc;
 check(address!=GMO_CPU+12 && address!=GMO_CPU+16 && address!=GMO_CPU+32 && address!=GMO_CPU+36 && address!=UINT64_C(0xf9030000));
 uint32_t word=(uint32_t)address^(view*UINT32_C(0x10204081));
 if(address==GMO_DIST+4)word=6;
 if(address==GMO_CPU+4 || address==GMO_CPU+0x14)word&=255;
 if(address==GMO_CPU+8 || address==GMO_CPU+0x1c)word&=7;
 *out=word;return 0;
}
void goc_copy_only_foreground_noop(void) {
 check(EXPECT_COPY_HOOK&&stage==5);
 if(case_id==6 && ready_seen)blocked=1;
 unsigned before=callbacks;
 if(case_id==6&&ready_seen){check(!goa_peek(1));withdrawn=1;}
 state=goa_poll(blocked);
 if(blocked&&ready_seen&&state==GOA_WITHDRAWN)withdrawn=1;
 check(callbacks-before<=1);
 if(blocked)check(callbacks==before);
 if(failed)check(!goa_peek(0));
 if(goa_peek(0))ready_seen=1;
 if(withdrawn)check(!goa_peek(0));
 stage=0;TcpFastTmrFlag=TcpSlowTmrFlag=1;
 if(turn==1200)finish();
}
/* Startup stubs never touch board registers, caches, network or worker mailbox. */
void init_platform(void) {}
void lwip_init(void) {}
void print_app_header(void) {}
void print(const char8 *message) {(void)message;}
void xil_printf(const char8 *format,...) {(void)format;}
int snprintf(char *out,size_t size,const char *format,...) {
 (void)format;static const char ip[]="1.2.3.4";check(size>=sizeof(ip));
 for(size_t i=0;i<sizeof(ip);i++)out[i]=ip[i];
 return sizeof(ip)-1;
}
struct netif *xemac_add(struct netif *netif,ip_addr_t *ip,ip_addr_t *mask,ip_addr_t *gw,unsigned char *mac,UINTPTR base) {
 (void)mac;(void)base;netif->ip_addr=*ip;netif->netmask=*mask;netif->gw=*gw;return netif;
}
void netif_set_default(struct netif *netif) {(void)netif;}
void netif_set_up(struct netif *netif) {(void)netif;}
err_t dhcp_start(struct netif *netif) {netif->ip_addr.addr=1;return ERR_OK;}
int genesys_management_start(const unsigned char *ip,size_t size) {check(size==7&&ip[0]=='1');return 0;}
int genesys_debug_start(void) {return 0;}
int genesys_kernel_start(void) {return 0;}
int start_application(void) {
 if(EXPECT_COPY_HOOK){struct gmo_callbacks cb={context,read_word,0};check(goa_arm(&cb)==(EXPECT_ADAPTER_ENABLED?GOA_PROGRESS:GOA_DISABLED));}
 TcpFastTmrFlag=TcpSlowTmrFlag=1;return 0;
}
void tcp_fasttmr(void) {check(stage==0);turn++;stage=1;}
void tcp_slowtmr(void) {check(stage==1);stage=2;}
int xemacif_input(struct netif *netif) {(void)netif;check(stage==2);stage=3;return 0;}
int transfer_data(void) {check(stage==3);stage=4;return 0;}
void genesys_kernel_poll(void) {
 check(stage==4);stage=5;
 blocked=case_id==7 || (case_id==1 && turn%5<3);
 if(!EXPECT_COPY_HOOK){stage=0;TcpFastTmrFlag=TcpSlowTmrFlag=1;if(turn==1200)finish();}
}
long gic_foreground_test_entry(const unsigned long *stack) {
 check(stack[0]==2);const char *arg=((const char *const *)(stack+1))[1];
 check(arg[0]>='0'&&arg[0]<='7'&&!arg[1]);case_id=(unsigned)(arg[0]-'0');
 main();check(0);return 99;
}
__asm__(".global _start\n_start:\nmov x0, sp\nbl gic_foreground_test_entry\nmov x8, #93\nsvc #0\n");
