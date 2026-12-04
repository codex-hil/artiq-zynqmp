/* SPDX-License-Identifier: MIT */
#ifndef GIC_VECTOR_CAPTURE_COPY_H
#define GIC_VECTOR_CAPTURE_COPY_H
#include <stdint.h>
/* COPY-ONLY UNBOUND ABI. No definition, handler install or runtime admission.
 * saved_area points to original176B integer save; all banked values are raw.
 * handler_daif is post-entry, not interrupted DAIF. View/image/request/atomic
 * ownership are not established by this interface. Must remain unresolved.
 */
#if defined(GFC_ENABLE_COPY_ONLY_CAPTURE) && GFC_ENABLE_COPY_ONLY_CAPTURE
void gfc_copy_capture_unbound(const void *saved_area,uint64_t elr,uint64_t spsr,
 uint64_t esr,uint64_t far,uint64_t mpidr,uint64_t current_el_raw,uint64_t handler_daif);
#endif
#endif
