/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_SINGLE_VIEW_RAM_H
#define GIC_SINGLE_VIEW_RAM_H
#include "gic_observer_mock.h"
/* RAM-only prototype; no MMIO/backend or CPU/security transition capability. */
enum gsv_state { GSV_IDLE,GSV_CLEAR,GSV_CONTEXT_BEGIN,GSV_WORDS,GSV_TYPER_END,
 GSV_CONTEXT_END,GSV_COMPARE,GSV_DONE,GSV_WITHDRAWN,GSV_INCOMPLETE,GSV_FAULT,
 GSV_BUSY,GSV_ALREADY_ARMED,GSV_DISABLED };
enum gsv_role { GSV_GEOMETRY_BEGIN,GSV_PAYLOAD,GSV_GEOMETRY_END };
struct gsv_callbacks {
 int (*context)(void *,unsigned bookend,unsigned ending,unsigned view,struct gmo_context *);
 int (*read)(void *,unsigned bookend,enum gsv_role,unsigned view,uint64_t,uint32_t *);
 void *opaque;
};
struct gsv_result {
 unsigned valid,view,word_count,other_view_unavailable;
 unsigned hardware_admitted,runtime_admitted,physical_complete;
 const uint32_t *words; /* private immutable sample; require fresh peek */
};
enum gsv_state gsv_arm(unsigned view,uint32_t expected_typer,const struct gsv_callbacks *);
enum gsv_state gsv_step(unsigned worker_blocked);
const struct gsv_result *gsv_peek(unsigned worker_blocked);
#endif
