#!/bin/bash
# SPDX-License-Identifier: LGPL-3.0-or-later
# Tiny isolated compiler test, no Vivado or hardware binding.
set -euo pipefail
cd "$(dirname "$0")"
prefix=/srv/nvme-fast-2/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf
"$prefix-gcc" --version > compiler.txt
for mode in disabled enabled negative; do
 flags=(-DGMO_TEST_A53)
 if [[ $mode != disabled ]]; then flags+=(-DGMO_ENABLE_MOCK_ONLY); fi
 if [[ $mode == negative ]]; then flags+=(-DGMO_FORCE_FAILURE); fi
 common=(-std=c11 -O2 -Wall -Wextra -Werror -mcpu=cortex-a53 -mgeneral-regs-only -ffreestanding -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage)
 "$prefix-gcc" "${common[@]}" "${flags[@]}" -c test_gic_observer_mock.c -o "$mode-test.o"
 "$prefix-gcc" "${common[@]}" "${flags[@]}" -c gic_mock_a53_support.c -o "$mode-support.o"
 "$prefix-gcc" -nostdlib -static -Wl,-e,_start -Wl,--build-id=none "$mode-test.o" "$mode-support.o" -o "$mode.elf"
 "$prefix-objdump" -d "$mode.elf" > "$mode.dis"
 "$prefix-nm" -u "$mode.elf" > "$mode.undefined"
 "$prefix-nm" -S "$mode.elf" > "$mode.nm"
done
sha256sum *.h *.c *.sh *.elf > artifacts.sha256
