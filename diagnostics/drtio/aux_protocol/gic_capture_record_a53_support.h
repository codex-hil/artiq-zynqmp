/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_CAPTURE_RECORD_A53_SUPPORT_H
#define GIC_CAPTURE_RECORD_A53_SUPPORT_H
#include <stddef.h>
#include <stdint.h>
/* Linux-user test ABI only, never included by the decoder itself. */
void gcr_a53_check(int);
void gcr_a53_pass(unsigned);
#define assert(x) gcr_a53_check(!!(x))
void *memset(void *,int,size_t);
void *memcpy(void *,const void *,size_t);
int memcmp(const void *,const void *,size_t);
void *malloc(size_t);
void free(void *);
int puts(const char *);
void *mmap(void *,size_t,int,int,int,long);
int mprotect(void *,size_t,int);
int munmap(void *,size_t);
long sysconf(int);
#define PROT_NONE 0
#define PROT_READ 1
#define PROT_WRITE 2
#define MAP_PRIVATE 2
#define MAP_ANONYMOUS 0x20
#define MAP_FAILED ((void*)-1)
#define _SC_PAGESIZE 30
#endif
