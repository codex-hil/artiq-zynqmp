/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_PUBLICATION_RAM_H
#define GIC_PUBLICATION_RAM_H
#include "gic_record_diagnostic_ram.h"
enum gpr_state {GPR_EMPTY,GPR_WRITING,GPR_READY,GPR_TAKEN,GPR_FAILED};
enum gpr_status {GPR_DISABLED,GPR_INVALID,GPR_REFUSED,GPR_BEGUN,GPR_CAPTURE_FAILED,GPR_PUBLISHED_UNVERIFIED,GPR_TAKEN_UNVERIFIED};
struct gpr_slot {unsigned state;uint64_t owner;struct gcr_record record;};
/* Caller preinitializes EMPTY/owner0 before exposure; no initialization/rearm API.
 * Accessible stable aligned disjoint RAM, serialized owner declarations only.
 * No atomics, interrupt exclusion, authentication, hook or retrieval backend.
 * Buffer preflight failure leaves all objects unchanged. Check current status.
 */
enum gpr_status gpr_begin(struct gpr_slot *,size_t,uint64_t);
enum gpr_status gpr_fail(struct gpr_slot *,size_t,uint64_t);
enum gpr_status gpr_finish(struct gpr_slot *,size_t,uint64_t,const uint8_t *,size_t,const struct gcr_raw_context *,size_t,unsigned);
enum gpr_status gpr_take(struct gpr_slot *,size_t,struct grd_view *,size_t);
#endif
