/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_FRAME_PROPOSAL_RAM_H
#define GIC_FRAME_PROPOSAL_RAM_H
#include "gic_frame_view_ram.h"
struct gfp_binding {
 uint8_t code_image[32],fault_image[32],text[36];
 uint64_t entry,load,recovery,end,request,fault_load,fault_recovery,address,esr;
 uint64_t output,ram_begin,ram_end,caller,text_begin,text_end;
 unsigned cpu,view,current_el,instruction;
};
struct gfp_event {
 uint8_t image[32];uint64_t request,pc,far,instruction,esr;
 unsigned cpu,view,current_el,handler_el,kind,active,nested,recoverable;
};
struct gfp_input {
 struct gfp_binding binding;struct gfp_event event;struct gfv_banked banked;
 uint8_t raw[208],layout[32];size_t raw_size,layout_size;
 uint64_t saved_sp;unsigned banked_present;
};
struct gfp_state { unsigned used; }; /* caller-owned, serialized, initially zero */
enum gfp_status { GFP_DISABLED,GFP_INVALID,GFP_CONSUMED,GFP_DELEGATE,GFP_PROPOSAL };
struct gfp_result {
 uint64_t target;
 unsigned target_known,hardware_admitted,runtime_admitted,physical_complete,recovery_performed,handler_installed;
};
/* Synthetic RAM packet only. No actual frame/context capture or ELR write.
 * Typed/aligned accessible stable objects, disjoint state/input/result required.
 * Buffer-contract failures leave all objects untouched. Every valid call consumes
 * a fresh state, even a logical refusal. Nonzero state refuses without reuse.
 * Always check current status; no reset API, atomicity or security boundary.
 */
enum gfp_status gfp_evaluate(struct gfp_state *,size_t,const struct gfp_input *,size_t,struct gfp_result *,size_t);
#endif
