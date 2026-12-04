#!/bin/bash
# SPDX-License-Identifier: LGPL-3.0-or-later
# Tiny isolated compile-only probe; no Vivado, board connection or deployment.
set -euo pipefail
cd "$(dirname "$0")"
prefix=/srv/nvme-fast-2/toolchains/arm-gnu/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-elf/bin/aarch64-none-elf
"$prefix-gcc" --version > compiler.txt
for mode in disabled enabled; do
 flags=()
 if [[ $mode == enabled ]]; then flags=(-DGMO_ENABLE_MOCK_ONLY); fi
 "$prefix-gcc" -std=c11 -O2 -Wall -Wextra -Werror -mcpu=cortex-a53 -mgeneral-regs-only -ffreestanding -fno-builtin -fstack-usage "${flags[@]}" -c gic_observer_a53_probe.c -o "$mode.o"
 "$prefix-objdump" -dr "$mode.o" > "$mode.dis"
 "$prefix-nm" -S "$mode.o" > "$mode.nm"
 "$prefix-readelf" -h -s "$mode.o" > "$mode.elf-info"
done
sha256sum gic_observer_mock.h gic_observer_a53_probe.c build-gic-observer-a53-probe.sh disabled.o enabled.o > artifacts.sha256
