/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_CAPTURE_RECORD_RAM_H
#define GIC_CAPTURE_RECORD_RAM_H
#include <stddef.h>
#include <stdint.h>
struct gcr_raw_context {uint64_t elr,spsr,esr,far,mpidr,current_el_raw,handler_daif;};
enum gcr_source {GCR_SYNTHETIC_DECLARATION=1,GCR_UNVERIFIED_DECLARATION=2};
enum gcr_status {GCR_DISABLED,GCR_INVALID,GCR_OVERLAP,GCR_COPIED_UNVERIFIED};
struct gcr_record {
 uint8_t saved[176];struct gcr_raw_context context;
 uint8_t image_sha256[32];uint64_t request_id;
 unsigned schema,frame_bytes,context_bytes,source_kind;
 unsigned image_known,security_view_known,request_known,cpu_known,far_valid_known;
 unsigned hardware_admitted,runtime_admitted,physical_complete,recovery_performed,handler_installed;
};
/* Caller-owned accessible stable RAM, aligned typed out/context, exact sizes.
 * Raw bytes may be unaligned. Disjoint output required. No pointer/SP address is
 * stored. Refusal/disabled leaves output unchanged; check current return status.
 * Copies declarations only. No hook definition, capture, decoding or admission.
 */
enum gcr_status gcr_build(struct gcr_record *,size_t,const uint8_t *,size_t,const struct gcr_raw_context *,size_t,unsigned);
#endif
