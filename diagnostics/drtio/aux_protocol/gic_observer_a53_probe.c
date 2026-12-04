/* SPDX-License-Identifier: LGPL-3.0-or-later */
/* Compile-only ABI/frame probe. No hardware callback or runtime binding. */
#include "gic_observer_mock.h"
_Static_assert(sizeof(struct gmo_context)==24,"context ABI changed");
_Static_assert(sizeof(struct gmo_bank)==2608,"bank ABI changed");
_Static_assert(sizeof(struct gmo_result)==5224,"result ABI changed");
_Static_assert(offsetof(struct gmo_result,banks)==8,"bank offset changed");
_Static_assert(offsetof(struct gmo_bank,words)==28,"word offset changed");
_Alignas(64) static struct gmo_result samples[2];
__attribute__((noinline)) enum gmo_status gmo_a53_probe(const struct gmo_callbacks *cb)
{
 return gmo_observe(&samples[0],sizeof(samples[0]),cb);
}
/* Distinct static buffers for future bookends; no collector is implemented. */
__attribute__((noinline)) enum gmo_status gmo_a53_second_probe(const struct gmo_callbacks *cb)
{
 return gmo_observe(&samples[1],sizeof(samples[1]),cb);
}
const uint32_t gmo_a53_layout[]={sizeof(struct gmo_context),sizeof(struct gmo_bank),
 sizeof(struct gmo_result),sizeof(samples),_Alignof(struct gmo_result),
 offsetof(struct gmo_result,banks),offsetof(struct gmo_bank,words),GMO_MAX_WORDS};
