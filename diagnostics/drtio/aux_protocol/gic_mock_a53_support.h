/* SPDX-License-Identifier: LGPL-3.0-or-later */
#ifndef GIC_MOCK_A53_SUPPORT_H
#define GIC_MOCK_A53_SUPPORT_H
#include <stddef.h>
void gic_test_check(int condition);
void gic_test_pass(unsigned checks);
#define assert(condition) gic_test_check(!!(condition))
#endif
