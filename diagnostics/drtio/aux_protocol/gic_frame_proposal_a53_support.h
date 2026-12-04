/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_FRAME_PROPOSAL_A53_SUPPORT_H
#define GIC_FRAME_PROPOSAL_A53_SUPPORT_H
#include <stddef.h>
#include <stdint.h>
void gfp_test_check(int);
#define assert(x) gfp_test_check(!!(x))
void *memset(void *,int,size_t);
void *memcpy(void *,const void *,size_t);
int memcmp(const void *,const void *,size_t);
int gfp_test_read(void *,size_t);
void gfp_test_emit(uint64_t,uint64_t);
void gfp_test_done(unsigned);
#endif
