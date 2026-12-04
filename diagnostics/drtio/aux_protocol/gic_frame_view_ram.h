/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_FRAME_VIEW_RAM_H
#define GIC_FRAME_VIEW_RAM_H
#include <stddef.h>
#include <stdint.h>
enum gfv_status { GFV_DISABLED, GFV_INVALID, GFV_OVERLAP, GFV_INTEGER_ONLY, GFV_WITH_BANKED };
struct gfv_banked {
 uint8_t image_sha256[32]; /* synthetic declaration, not authentication */
 uint64_t elr,spsr;
 unsigned cpu,view,handler_el,same_stack_claim,synthetic;
};
struct gfv_view {
 uint64_t slots[22]; /* real saved slots only; no fabricated X20-X28 */
 uint64_t saved_sp,elr,spsr,interrupted_sp;
 unsigned banked_known,interrupted_sp_known;
 unsigned hardware_admitted,runtime_admitted,physical_complete;
};
/* RAM-only. Caller supplies stable accessible buffers, typed/aligned out/context.
 * Raw bytes may be unaligned. Inputs and out must not overlap. On every refusal
 * or disabled return, out is unchanged: ALWAYS check this call's return status.
 * No capture, proposal, handler, MMIO, time bound or register writes.
 */
enum gfv_status gfv_decode(struct gfv_view *,size_t,const unsigned char *,size_t,
 uint64_t,const struct gfv_banked *,size_t,const uint8_t *,size_t);
/* Returns 0 for absent/invalid register, leaving slot untouched. */
int gfv_slot_for_register(unsigned,unsigned *);
#endif
