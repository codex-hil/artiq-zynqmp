# SPDX-License-Identifier: LGPL-3.0-or-later
"""Recompute both file layers, never accept cached caller PASS objects."""
from dataclasses import dataclass
from gic_slot_manifest_preflight import validate
from gic_slot_elf_layout import inspect
@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    slot: tuple[int,int] | None = None
    footprint: tuple[int,int] | None = None
    static_reservation_validated: bool = False
    cache_visibility_validated: bool = False
    hardware_admitted: bool = False
    recovery_admitted: bool = False

def evaluate(manifest,artifacts):
    pre=validate(manifest,artifacts)
    if pre.status!='PREFLIGHT_ONLY':return Result('REFUSED','manifest: '+pre.reason)
    s=manifest['static']
    elf=inspect(artifacts['image'],s['image_sha256'],s['slot_symbol'],s['section'],s['slot_begin'])
    if elf.status!='ELF_LAYOUT_ONLY':return Result('REFUSED','ELF: '+elf.reason)
    if elf.section_type!=s['section_type'] or elf.section_flags!=s['section_flags']:
        return Result('REFUSED','manifest/ELF section metadata mismatch')
    if elf.slot!=(s['slot_begin'],s['slot_begin']+s['slot_bytes']):return Result('REFUSED','manifest/ELF slot mismatch')
    if not(s['allocation_begin']<=elf.section[0]<elf.section[1]<=s['allocation_end']):return Result('REFUSED','whole slot section not in allocation')
    lo,hi=pre.footprint
    for name,begin,end in elf.neighbors:
        if lo<end and begin<hi:return Result('REFUSED','ELF neighbor shares footprint: '+name)
    return Result('COMBINED_LAYOUT_ONLY','Ownership, map/linker semantics, actual granules/MMU and live visibility remain unqualified',elf.slot,pre.footprint)
