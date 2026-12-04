/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_FOREGROUND_RAM_ADAPTER_H
#define GIC_FOREGROUND_RAM_ADAPTER_H
#include "gic_observer_mock.h"
/* Isolated RAM-only API, not a firmware/live GIC integration. Ordinary single
 * foreground owner only; callbacks/context must stay immutable and bounded.
 * Peek must be fresh before use; cached pointers cannot be revoked remotely.
 */
enum goa_status { GOA_DISABLED,GOA_IDLE,GOA_PROGRESS,GOA_BUSY,GOA_READY,
 GOA_WITHDRAWN,GOA_INCOMPLETE,GOA_FAULT,GOA_ALREADY_ARMED };
enum goa_status goa_arm(const struct gmo_callbacks *callbacks);
enum goa_status goa_poll(unsigned worker_blocked);
const struct gmo_result *goa_peek(unsigned worker_blocked);
#endif
