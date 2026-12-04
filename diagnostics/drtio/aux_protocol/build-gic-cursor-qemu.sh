#!/bin/bash
# SPDX-License-Identifier: LGPL-3.0-or-later
# Tiny isolated compile/link of RAM test; no board connection or runtime changes.
set -euo pipefail
cd "$(dirname "$0")"
prefix=/srv/nvme-fast-2/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf
"$prefix-gcc" --version > compiler.txt
for mode in disabled enabled negative; do
 flags=(-DGOC_TEST_A53)
 if [[ $mode != disabled ]]; then flags+=(-DGOC_ENABLE_MOCK_ONLY); fi
 if [[ $mode == negative ]]; then flags+=(-DGOC_FORCE_FAILURE); fi
 common=(-std=c11 -O2 -Wall -Wextra -Werror -mcpu=cortex-a53 -mgeneral-regs-only -ffreestanding -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage)
 "$prefix-gcc" "${common[@]}" "${flags[@]}" -c test_gic_observer_cursor_mock.c -o "$mode-test.o"
 "$prefix-gcc" "${common[@]}" "${flags[@]}" -c gic_cursor_a53_support.c -o "$mode-support.o"
 "$prefix-gcc" -nostdlib -static -Wl,-e,_start -Wl,--build-id=none "$mode-test.o" "$mode-support.o" -o "$mode.elf"
 "$prefix-objdump" -d "$mode.elf" > "$mode.dis"
 "$prefix-nm" -u "$mode.elf" > "$mode.undefined"
 "$prefix-nm" -S "$mode.elf" > "$mode.nm"
done
sha256sum *.h *.c *.sh *.elf > artifacts.sha256
