/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_FAULT_LOAD_A53_H
#define GIC_FAULT_LOAD_A53_H
#include <stdint.h>
/* Compile-only ABI specimen. No handler/transport binding or execution admitted.
 * Success=0 writes one raw word to private RAM. Recovery-label path=2 leaves it
 * unchanged. No caller-supplied MMIO address, stack use or callee-saved clobber.
 * Labels are not permission to change an exception frame. See contract doc.
 */
#if defined(GFL_ENABLE_COMPILE_ONLY) && GFL_ENABLE_COMPILE_ONLY
unsigned gfl_typer_probe(uint32_t *private_output);
extern const unsigned char gfl_load_pc[],gfl_recovery_pc[],gfl_probe_end[];
#endif
#endif
