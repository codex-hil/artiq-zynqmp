#!/bin/bash
# SPDX-License-Identifier: LGPL-3.0-or-later
# Tiny isolated RAM-only adapter test build; no firmware/backend binding.
set -euo pipefail
cd "$(dirname "$0")"
prefix=/srv/nvme-fast-2/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf
"$prefix-gcc" --version > compiler.txt
for mode in disabled enabled explicit-zero negative; do
 flags=(-DGOA_TEST_A53)
 case $mode in
  enabled) flags+=(-DGOA_ENABLE_RAM_ONLY=1);;
  negative) flags+=(-DGOA_ENABLE_RAM_ONLY=1 -DGOA_FORCE_FAILURE);;
  explicit-zero) flags+=(-DGOA_ENABLE_RAM_ONLY=0);;
 esac
 common=(-std=c11 -O2 -Wall -Wextra -Werror -mcpu=cortex-a53 -mgeneral-regs-only -ffreestanding -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage)
 for unit in gic_foreground_ram_adapter test_gic_foreground_ram_adapter gic_adapter_a53_support; do
  "$prefix-gcc" "${common[@]}" "${flags[@]}" -c "$unit.c" -o "$mode-$unit.o"
 done
 "$prefix-gcc" -nostdlib -static -Wl,-e,_start -Wl,--build-id=none "$mode-gic_foreground_ram_adapter.o" "$mode-test_gic_foreground_ram_adapter.o" "$mode-gic_adapter_a53_support.o" -o "$mode.elf"
 "$prefix-objdump" -d "$mode.elf" > "$mode.dis"
 "$prefix-nm" -u "$mode.elf" > "$mode.undefined"
 "$prefix-nm" -S "$mode-gic_foreground_ram_adapter.o" > "$mode-adapter.nm"
done
sha256sum *.h *.c *.sh *.elf *-gic_foreground_ram_adapter.o > artifacts.sha256
