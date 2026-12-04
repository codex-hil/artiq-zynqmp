/* SPDX-License-Identifier: LGPL-3.0-or-later */
#include "gic_foreground_ram_adapter.h"
#if defined(GOA_ENABLE_RAM_ONLY) && GOA_ENABLE_RAM_ONLY
#define GOC_ENABLE_MOCK_ONLY
#include "gic_observer_cursor_mock.h"
_Alignas(64) static struct goc_cursor owner;
static enum goa_status status(enum goc_phase phase) {
 switch(phase) {
 case GOC_NEW:return GOA_IDLE;
 case GOC_CLEAR:case GOC_CONTEXT:case GOC_READ:return GOA_PROGRESS;
 case GOC_BUSY:return GOA_BUSY;
 case GOC_DONE:return owner.staging.valid?GOA_READY:GOA_WITHDRAWN;
 case GOC_FAULT:return owner.staging.status==GMO_INCOMPLETE?GOA_INCOMPLETE:GOA_FAULT;
 default:return GOA_DISABLED;
 }
}
enum goa_status goa_arm(const struct gmo_callbacks *callbacks) {
 if(owner.active)return GOA_BUSY;
 if(owner.phase!=GOC_NEW)return GOA_ALREADY_ARMED;
 return status(goc_arm(&owner,callbacks));
}
enum goa_status goa_poll(unsigned worker_blocked) {
 return status(goc_step(&owner,worker_blocked));
}
const struct gmo_result *goa_peek(unsigned worker_blocked) {
 return goc_publish(&owner,worker_blocked);
}
#else
/* No private cursor/BSS or callback calls in the default-disabled object. */
enum goa_status goa_arm(const struct gmo_callbacks *callbacks) {(void)callbacks;return GOA_DISABLED;}
enum goa_status goa_poll(unsigned worker_blocked) {(void)worker_blocked;return GOA_DISABLED;}
const struct gmo_result *goa_peek(unsigned worker_blocked) {(void)worker_blocked;return NULL;}
#endif
