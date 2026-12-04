/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_RECORD_DIAGNOSTIC_RAM_H
#define GIC_RECORD_DIAGNOSTIC_RAM_H
#include "gic_capture_record_ram.h"
struct grd_view {
 uint64_t slots[22];
 struct gcr_raw_context unverified_context;
 uint64_t saved_sp,interrupted_sp;
 unsigned saved_sp_known,interrupted_sp_known,banked_known;
 unsigned hardware_admitted,runtime_admitted,physical_complete,recovery_performed,handler_installed;
};
enum grd_status {GRD_DISABLED,GRD_INVALID,GRD_OVERLAP,GRD_DIAGNOSTIC_ONLY};
/* Stable accessible aligned caller RAM, disjoint input/output, serialized.
 * Current status is a caller declaration, NOT a freshness/authentication token.
 * Refusal leaves output unchanged. No SP reconstruction, proposal or admission.
 */
enum grd_status grd_decode(struct grd_view *,size_t,const struct gcr_record *,size_t,enum gcr_status);
#endif
