# GIC access-semantics review — 2026-12-04

Status: documentation review only; LIVE BACKEND NOT ADMITTED.
No device command, register access, lease acquisition or deployment occurred.

## Primary-source findings

AMD UG1087 revision1.11 (2025-06-20) maps ACPU_GIC at0xF9000000,
Distributor at0xF9010000 and CPU interface at0xF9020000. Its table classifies
TYPER/RPR as RO, CTLR/group/priority/target/configuration/BPR/ABPR as RW,
and EOI/aliasedEOI/deactivation as WO. These types alone do not establish
that a read is observational: IAR and AIAR also appear as RO.
[AMD register summary](https://docs.amd.com/r/en-US/ug1087-zynq-ultrascale-registers/GIC400-Module)

AMD explicitly maps GICC_DIR at0xF9030000, not simply CPU+0x1000.
[AMD GICC_DIR](https://docs.amd.com/r/en-US/ug1087-zynq-ultrascale-registers/GICC_DIR-GIC400-Register?contentId=xfwjwzOBbxJxjzab3lM3hw)

Arm DDI0471A r0p0 sections3.1/3.2.1 and table3-6 describe32-bit,
little-endian access, security-dependent banking and CPU-private state.
The bus transaction attributes select the security view; a software label
cannot select it. Table3-6 makes ABPR Secure-access-only, and gives generic
DIR offset0x1000. These generic offsets do not override the AMD SoC map.
Virtual-interface aliases are not a substitute for physical CPU-interface
provenance. This older IP revision is a reference, not detected board revision.
[Arm GIC-400 TRM](https://documentation-service.arm.com/static/5f0434f6cafe527e86f5d6ce#page=33)

Arm IHI0048B.b sections4.3.2/4.3.5 describe TYPER capacity and enable reads;
capacity is not a census of implemented/enabled interrupts. ISENABLER0 is
CPU-banked, and Group0 bits can read zero to Non-secure accesses. Sections
3.5/4.4.2/4.4.3/4.4.6 make priority/PMR/BPR/RPR interpretation depend on
security and control state. Sections4.4.4/4.4.9 specify acknowledgement by
IAR/AIAR reads; those are not snapshot registers. ABPR aliases the Non-secure
binary point, rather than proving an independent Non-secure capture. Thus
zero can mean hidden/inaccessible state, not absence of enabled sources.
[Arm GICv2 architecture](https://documentation-service.arm.com/static/5f8ff196f86e16515cdbf969?token=)

AMD UG1085 revision2.6 states CPU-private GIC registers have restricted AXI
access. Its DAP description permits authenticated memory access but does not
establish that a PSU/AP0 read selects CPU0's GIC bank/security view.
[APU-specific features](https://docs.amd.com/r/en-US/ug1085-zynq-ultrascale-trm/APU-specific-GIC-Features?contentId=s7Dbq~WBQRknmwSwfDahoA),
[DAP](https://docs.amd.com/r/en-US/ug1085-zynq-ultrascale-trm/Debug-Access-Port?contentId=hgnQ5Fs_WZdeBYJO5T~Nhw)

## Project decisions derived from this review

- Preserve the exact read allowlist. Add explicit AEOIR0xF9020024 and AMD
  DIR0xF9030000 exclusions; retain generic0xF9021000 as a conservative excluded
  address. All were already outside the allowlist. No write operation exists.
- Existing mock schema remains synthetic/structural only. It must not be used
  to present an inaccessible ABPR or hidden Group0 field as a genuine measured
  zero. Do not copy a Secure ABPR into a fabricated Non-secure sample.
- Keep raw values tied to proven transaction security, CPU bank and context;
  never compare priority bytes across views as if they were the same scale.
- No bulk scan, status clearing, security transition, forced access, CPU halt
  or IRQ-mask change follows from this review. A failed/inaccessible view must
  stop or return INCOMPLETE. Ordinary foreground EL/DAIF sampling does not
  certify the IRQ entry context or exclude nesting.
- Do not infer implemented slots from the retained BSP's195-source profile,
  or physical capabilities from the generic1020-slot stress fixture.

## Next bounded offline step

Specify a versioned capture manifest that distinguishes measured, unavailable,
security-filtered and aliased values; preserve raw words and explicit transport
provenance. Test that unknown bank/security identity and substituted zeros
cannot be promoted to a complete physical observation. Keep the existing
mock-v1 schema unchanged and make no live backend/deployment binding.
