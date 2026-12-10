# SPDX-License-Identifier: LGPL-3.0-or-later
"""Offline real Migen construction/finalization; no external synthesis tools."""
import hashlib,json,os,pathlib,subprocess,sys,tarfile
src=pathlib.Path.cwd();out=pathlib.Path(os.environ['BUILD_ARTIFACTS'])
if '--case' not in sys.argv:
    manifest=json.loads((src/'source-manifest.json').read_text())
    assert hashlib.sha256((src/'sources.tar.gz').read_bytes()).hexdigest()==manifest['archive_sha256']
    with tarfile.open(src/'sources.tar.gz') as tar:
        for item in tar.getmembers():
            assert item.isfile() and not pathlib.PurePosixPath(item.name).is_absolute() and '..' not in pathlib.PurePosixPath(item.name).parts
        tar.extractall(src)
    for name,digest in manifest['files'].items():assert hashlib.sha256((src/name).read_bytes()).hexdigest()==digest,name
    # Exact public cp310 NumPy wheel, private job-local extraction only.
    import zipfile
    binding=json.loads((src/'wheel-binding.json').read_text())
    wheel=src/binding['filename'];assert hashlib.sha256(wheel.read_bytes()).hexdigest()==binding['sha256']
    with zipfile.ZipFile(wheel) as archive:
        for member in archive.namelist():
            assert not pathlib.PurePosixPath(member).is_absolute() and '..' not in pathlib.PurePosixPath(member).parts
        archive.extractall(src/'deps')
    reports=[]
    for mode in ['default-v2.1','explicit-v1.1','explicit-v2.1']:
        env=dict(os.environ,PYTHONPATH=str(src/'deps'),PYRSISTENT_NO_C_EXTENSION='1')
        p=subprocess.run([sys.executable,__file__,'--case',mode],env=env,capture_output=True,text=True,timeout=90)
        (out/(mode+'.stdout')).write_text(p.stdout);(out/(mode+'.stderr')).write_text(p.stderr)
        assert p.returncode==0,(mode,p.stdout,p.stderr)
        reports.append(json.loads((out/(mode+'.json')).read_text()))
    r={'status':'MIGEN_VERILOG_XDC_GENERATION_PASS','cases':reports,'source_files_verified':len(manifest['files']),'archive_sha256':manifest['archive_sha256'],'hardware_access':False,'synthesis_run':False,'timing_qualified':False,'actual_board_revision_verified':False,'ethernet_mac_implemented':False}
    (out/'report.json').write_text(json.dumps(r,indent=2)+'\n')
    raise SystemExit(0)
# Child imports only the explicit source snapshot, using actual HDL classes.
import importlib.util
from prepare_satellite_port_copy import prepare
from migen import Instance
from artiq.coredevice import jsondesc
mode=sys.argv[sys.argv.index('--case')+1];rev=mode.split('-',1)[1]
source=(src/'deps/artiq/gateware/targets/kasli.py').read_text()
ports=(1,2) if rev=='v1.1' else (1,2,3)
if mode.startswith('explicit'):
    text,meta=prepare(source,hw_rev=rev,ports=ports)
else:
    text,meta=prepare(source);ports=(0,1,2,3)
copy=out/(mode+'-target.py');copy.write_text(text)
spec=importlib.util.spec_from_file_location('candidate_'+mode.replace('.','_').replace('-','_'),copy);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
description=jsondesc.load(src/'description.json');description['hw_rev']=rev
soc=module.GenericSatellite(description,hw_rev=rev)
n=len(ports);assert len(soc.gt_drtio.channels)==n and len(soc.gt_drtio.gtps)==n
assert soc.drtioaux_csr_group==['drtioaux'+str(i) for i in range(n)]
assert soc.drtiorep_csr_group==['drtiorep'+str(i) for i in range(n-1)]
matched=soc.platform.constraint_manager.matched
padmap={resource[1]:obj for resource,obj in matched if resource[0]=='sfp'}
assert set(padmap)==set(ports),(mode,list(padmap),ports)
controls=[resource[1] for resource,obj in matched if resource[0]=='sfp_ctl']
if rev=='v1.1':assert set(controls)==set(ports),controls
else:assert not controls,controls
assert soc.config['DRTIO_ROLE']=='satellite' and 'ethphy' not in soc.csr_devices and 'ethmac' not in soc.csr_devices
# Actual module finalization/fragment, including CSR banks and memory map.
fragment=soc.get_fragment()
instances=[x for x in fragment.specials if isinstance(x,Instance) and x.of=='GTPE2_CHANNEL']
assert len(instances)==n,(mode,len(instances),n)
actual=[]
for i,port in enumerate(ports):
    pads=padmap[port]
    found=[]
    for instance in instances:
        io={x.name:x.expr for x in instance.items if isinstance(x,(Instance.Input,Instance.Output,Instance.InOut))}
        if io.get('GTPTXP') is pads.txp:
            assert io.get('GTPTXN') is pads.txn and io.get('GTPRXP') is pads.rxp and io.get('GTPRXN') is pads.rxn
            found.append(instance)
    assert len(found)==1,(mode,port,len(found))
    actual.append({'logical_channel':i,'physical_sfp':port,'role':'upstream' if i==0 else 'repeater','rx_domain':'rtio_rx'+str(i)})
# Check the actual channel0 clock assignment targets first selected GTP.
clk=soc.gt_drtio.cd_rtio_rx0.clk;sourceclk=soc.gt_drtio.gtps[0].cd_rtio_rx.clk
assert any(getattr(stmt,'l',None) is clk and getattr(stmt,'r',None) is sourceclk for stmt in fragment.comb)
regions=soc.get_memory_regions();aux=[(name,origin,length) for name,origin,length in regions if name.startswith('drtioaux')]
assert len(aux)==n,aux
for i in range(n):assert ('drtioaux'+str(i)+'_mem',0xd0000000+0x4000*i,0x4000) in aux,aux
csr=[(name,origin,busword) for name,origin,busword,items in soc.get_csr_regions()]
for i in range(n):assert any(name=='drtioaux'+str(i) for name,origin,busword in csr),csr
r={'status':'ACTUAL_MIGEN_CONSTRUCTION_FRAGMENT_PASS','mode':mode,'hw_rev_fixture':rev,'selected_ports':list(ports),'gtpe2_instances':len(instances),'gtp_pad_identity_checked':actual,'physical_control_ports':controls,'channel0_rx_clock_first_gtp':True,'aux_memory_regions':aux,'csr_regions':csr,'fragment_special_count':len(fragment.specials),'copy_sha256':hashlib.sha256(text.encode()).hexdigest(),'actual_revision_selected':False,'hardware_access':False,'synthesis_run':False}
# Same preparation as the pinned Vivado backend, but never execute external tools.
from migen.build.xilinx.vivado import _build_xdc
soc.platform.finalize(fragment)
tool=soc.platform.toolchain
tool._convert_clocks(soc.platform,fragment)
tool._constrain(soc.platform)
v=soc.platform.get_verilog(fragment,name='top')
sc,pc=soc.platform.resolve_signals(v.ns)
folder=out/mode;folder.mkdir()
v.write(str(folder/'top.v'))
for filename,content in v.data_files.items():
    assert pathlib.Path(filename).name==filename
    (folder/filename).write_text(content)
import shutil
source_files=[]
for filename,language,library in sorted(soc.platform.sources):
    original=pathlib.Path(filename);assert original.is_file(),filename
    assert original.suffix in ['.v','.vh'],filename
    shutil.copy2(original,folder/original.name)
    source_files.append(original.name)
(folder/'source-closure.json').write_text(json.dumps({'device':soc.platform.device,'rtl':source_files,'data_files':sorted(v.data_files),'revision_fixture':rev,'physical_revision_selected':False},indent=2)+'\n')
xdc=_build_xdc(sc,pc);(folder/'top.xdc').write_text(xdc)
checks=[]
for port in ports:
    pads=padmap[port]
    for field in ['txp','txn','rxp','rxn']:
        signal=getattr(pads,field);name=v.ns.get_name(signal)
        rows=[row for row in sc if row[0]==name]
        assert len(rows)==1 and len(rows[0][1])==1,(port,field,name,rows)
        pin=rows[0][1][0]
        assert 'set_property LOC '+pin+' [get_ports {'+name+'}]' in xdc,(pin,name)
        assert name in str(v.main_source)
        checks.append({'sfp':port,'field':field,'signal':name,'package_pin':pin})
assert str(v.main_source).count('GTPE2_CHANNEL #(')==n
r['generated_files']={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in folder.iterdir() if f.is_file()}
r['pin_bindings']=checks
r['verilog_xdc_generated']=True
r['status']='GENERATED_VERILOG_XDC_PIN_BINDING_PASS'
(out/(mode+'.json')).write_text(json.dumps(r,indent=2)+'\n')
