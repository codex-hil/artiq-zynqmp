# SPDX-License-Identifier: LGPL-3.0-or-later
"""Generate text-only Kasli SatelliteBase copy. Never edit upstream/deploy."""
import ast
import hashlib

SUPPORTED={'v1.0':3,'v1.1':3,'v2.0':4,'v2.1':4}

def prepare(source, *, hw_rev=None, ports=None):
    if hw_rev is None and ports is None:
        return source, {'kind':'unchanged-default','sha256':hashlib.sha256(source.encode()).hexdigest()}
    if hw_rev not in SUPPORTED or type(ports) is not tuple or not ports:
        raise ValueError('explicit supported revision and ordered port tuple required')
    if any(type(p) is not int or p<=0 or p>=SUPPORTED[hw_rev] for p in ports) or len(set(ports))!=len(ports):
        raise ValueError('unique valid DRTIO ports required; Ethernet sfp0 excluded')
    tree=ast.parse(source);sat=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='SatelliteBase')
    lines=source.splitlines(keepends=True);body=''.join(lines[sat.lineno-1:sat.end_lineno])
    original=body
    signature='    def __init__(self, rtio_clk_freq=125e6, enable_sata=False, with_wrpll=False, *, gateware_identifier_str=None, hw_rev="v2.0", **kwargs):\n'
    if body.count(signature)!=1:raise ValueError('constructor source changed')
    guard=(f'        if hw_rev != {hw_rev!r}:\n            raise ValueError("Explicit-port candidate revision mismatch")\n'
           '        if enable_sata:\n            raise ValueError("Explicit-port candidate forbids SATA uplink")\n'
           f'        drtio_sfp_ports = {ports!r}\n')
    body=body.replace(signature,signature+guard)
    old='''        drtio_data_pads += [platform.request("sfp", i) for i in range(3)]
        if self.platform.hw_rev in ("v2.0", "v2.1"):
            drtio_data_pads.append(platform.request("sfp", 3))'''
    if body.count(old)!=1:raise ValueError('pad selection source changed')
    body=body.replace(old,'        drtio_data_pads += [platform.request("sfp", i) for i in drtio_sfp_ports]')
    old='sfp_ctls = [platform.request("sfp_ctl", i) for i in range(3)]'
    if body.count(old)!=1:raise ValueError('control selection source changed')
    body=body.replace(old,'sfp_ctls = [platform.request("sfp_ctl", i) for i in drtio_sfp_ports]')
    old='''            self.comb += [self.virtual_leds.get(i).eq(channel.rx_ready)
                          for i, channel in enumerate(sfp_channels)]'''
    if body.count(old)!=1:raise ValueError('LED source changed')
    body=body.replace(old,'''            self.comb += [self.virtual_leds.get(port).eq(channel.rx_ready)
                          for port, channel in zip(drtio_sfp_ports, sfp_channels)]''')
    copied=''.join(lines[:sat.lineno-1])+body+''.join(lines[sat.end_lineno:]);ast.parse(copied)
    mapping=[{'logical_channel':i,'physical_sfp':p,'role':'upstream' if i==0 else 'repeater','aux_csr':'drtioaux'+str(i),'rx_domain':'rtio_rx'+str(i),'repeater_csr':None if i==0 else 'drtiorep'+str(i-1)} for i,p in enumerate(ports)]
    return copied,{'kind':'TEXT_ONLY_NOT_ELABORATED','hw_rev':hw_rev,'ports':list(ports),'mapping':mapping,'ethernet_port_requested_by_drtio':False,'ethernet_mac_implemented':False,'actual_board_revision_verified':False,'hardware_admitted':False,'source_sha256':hashlib.sha256(source.encode()).hexdigest(),'copy_sha256':hashlib.sha256(copied.encode()).hexdigest(),'limits':['Physical connector mapping/revision remain separate gates','No GTP placement/clock routing/CSR elaboration or firmware build proof','Unchanged channel0 clock/recovery code follows first chosen pad only in source; actual PHY requires elaboration and timing qualification']}
