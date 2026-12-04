/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_OBSERVER_MOCK_H
#define GIC_OBSERVER_MOCK_H
/* MOCK ONLY. No MMIO/backend, bank selection, lease, or deployment binding.
 * Callbacks must return promptly; read-count bound is not a time bound.
 * Caller serializes access and supplies exclusive, nonaliasing output storage.
 */
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define GMO_MAX_WORDS 645u
#define GMO_DIST UINT64_C(0xf9010000)
#define GMO_CPU UINT64_C(0xf9020000)
enum gmo_status { GMO_DISABLED, GMO_INCOMPLETE, GMO_READ_ERROR,
                  GMO_INVALID, GMO_COMPLETE_SYNTHETIC };
struct gmo_context { unsigned view, cpu, current_el; uint64_t daif; };
struct gmo_bank { struct gmo_context context; uint32_t count, words[GMO_MAX_WORDS]; };
struct gmo_result { enum gmo_status status; unsigned valid; struct gmo_bank banks[2]; };
/* Callback return: 0 success, 1 unavailable, any other value error. */
struct gmo_callbacks {
 int (*context)(void *, unsigned, struct gmo_context *);
 int (*read)(void *, unsigned, uint64_t, uint32_t *);
 void *opaque;
};
static inline enum gmo_status gmo_observe(struct gmo_result *out, size_t size,
                                         const struct gmo_callbacks *cb)
{
 if (!out || size < sizeof(*out)) return GMO_INVALID; /* no buffer access */
 memset(out,0,sizeof(*out));
#ifndef GMO_ENABLE_MOCK_ONLY
 (void)cb;
 out->status=GMO_DISABLED;
 return GMO_DISABLED;
#else
 enum gmo_status failure=GMO_INVALID;
 if (!cb || !cb->context || !cb->read) goto fail;
 for (unsigned view=0;view<2;view++) {
  struct gmo_bank *bank=&out->banks[view];
  int rc=cb->context(cb->opaque,view,&bank->context);
  if (rc) { failure=rc==1?GMO_INCOMPLETE:GMO_READ_ERROR;goto fail; }
  if (bank->context.view!=view || bank->context.cpu!=0 ||
      bank->context.current_el<1 || bank->context.current_el>3) goto fail;
  uint32_t typer=0;
  rc=cb->read(cb->opaque,view,GMO_DIST+4,&typer);
  if (rc) { failure=rc==1?GMO_INCOMPLETE:GMO_READ_ERROR;goto fail; }
  bank->words[bank->count++]=typer;
  unsigned slots=((typer&31u)+1u)*32u;
  if (slots>1020u) slots=1020u;
  if (view && ((out->banks[0].words[0]&31u)!=(typer&31u))) goto fail;
  const unsigned cpu_offsets[]={0,4,8,0x1c,0x14};
  const unsigned offsets[]={0x100,0x80,0x400,0x800,0xc00};
  const unsigned divisors[]={32,32,4,4,16};
  /* Exactly five CPU words, distributor CTLR and five bounded arrays. */
  for (unsigned group=0;group<7;group++) {
   unsigned n=group==0?5u:group==1?1u:(slots+divisors[group-2]-1)/divisors[group-2];
   for (unsigned i=0;i<n;i++) {
    uint64_t address=group==0?GMO_CPU+cpu_offsets[i]:
                     group==1?GMO_DIST:GMO_DIST+offsets[group-2]+4u*i;
    uint32_t word=0;
    if (bank->count>=GMO_MAX_WORDS) goto fail;
    rc=cb->read(cb->opaque,view,address,&word);
    if (rc) { failure=rc==1?GMO_INCOMPLETE:GMO_READ_ERROR;goto fail; }
    if (group==0 && ((i==1 || i==4)?word>255u:(i==2 || i==3)?word>7u:0)) goto fail;
    if (group==2 && slots==1020u && i==31u && (word>>28)) goto fail;
    bank->words[bank->count++]=word;
   }
  }
 }
 out->valid=1;out->status=GMO_COMPLETE_SYNTHETIC;
 return out->status;
fail:
 /* Partial bytes are never retained as usable observation data. */
 memset(out,0,sizeof(*out));out->status=failure;return failure;
#endif
}
#endif
