# SPDX-License-Identifier: LGPL-3.0-or-later
"""Text/AST/fake-pad controls only; no Migen elaboration or hardware."""
import ast,hashlib,itertools,json,os,pathlib,types
from prepare_satellite_port_copy import prepare
source=pathlib.Path('kasli-target.py').read_text();count=0
assert prepare(source)[0]==source;count+=1
original=ast.parse(source)
def satellite(tree):return next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='SatelliteBase')
def ctor(tree):return next(n for n in satellite(tree).body if isinstance(n,ast.FunctionDef) and n.name=='__init__')
original_other=[ast.dump(n) for n in original.body if not isinstance(n,ast.ClassDef) or n.name!='SatelliteBase']
original_methods=[ast.dump(n) for n in satellite(original).body if not isinstance(n,ast.FunctionDef) or n.name!='__init__']
reports=[]
for rev,available in [('v1.0',3),('v1.1',3),('v2.0',4),('v2.1',4)]:
 for length in range(1,available):
  for ports in itertools.permutations(range(1,available),length):
   text,report=prepare(source,hw_rev=rev,ports=ports);tree=ast.parse(text);c=ctor(tree)
   assert [ast.dump(n) for n in tree.body if not isinstance(n,ast.ClassDef) or n.name!='SatelliteBase']==original_other
   assert [ast.dump(n) for n in satellite(tree).body if not isinstance(n,ast.FunctionDef) or n.name!='__init__']==original_methods
   # Run only isolated newly inserted guard statements, no source imports/SoC init.
   prefix=compile(ast.Module(body=c.body[:3],type_ignores=[]),'guards','exec');env=dict(hw_rev=rev,enable_sata=False);exec(prefix,env);assert env['drtio_sfp_ports']==ports
   for bad in [dict(hw_rev='unsupported',enable_sata=False),dict(hw_rev=rev,enable_sata=True)]:
    try:exec(prefix,bad)
    except ValueError:pass
    else:raise AssertionError('guard failed')
   requests=[]
   class Platform:
    def request(self,name,index):requests.append((name,index));return (name,index)
   pad=next(n for n in c.body if isinstance(n,ast.AugAssign) and isinstance(n.target,ast.Name) and n.target.id=='drtio_data_pads')
   env=dict(platform=Platform(),drtio_sfp_ports=ports,drtio_data_pads=[]);exec(compile(ast.Module(body=[pad],type_ignores=[]),'pads','exec'),env)
   assert requests==[('sfp',p) for p in ports] and all(p!=0 for _,p in requests)
   assert env['drtio_data_pads']==requests
   controls=next(n for n in ast.walk(c) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='sfp_ctls' for t in n.targets))
   requests.clear();exec(compile(ast.Module(body=[controls],type_ignores=[]),'controls','exec'),env);assert requests==[('sfp_ctl',p) for p in ports]
   class LED:
    def __init__(self,index):self.index=index
    def eq(self,value):return self.index,value
   ledself=types.SimpleNamespace(virtual_leds=types.SimpleNamespace(get=lambda p:LED(p)))
   ledexpr=next(n for n in ast.walk(c) if isinstance(n,ast.ListComp) and any(isinstance(x,ast.Attribute) and x.attr=='virtual_leds' for x in ast.walk(n)))
   got=eval(compile(ast.Expression(ledexpr),'leds','eval'),dict(self=ledself,drtio_sfp_ports=ports,sfp_channels=[types.SimpleNamespace(rx_ready=i) for i in range(len(ports))]))
   assert got==[(p,i) for i,p in enumerate(ports)]
   # Channel0 synchronizer/WRPLL/first-GTP source tail is byte-identical.
   suffix='        self.submodules.rtio_tsc = rtio.TSC(glbl_fine_ts_width=3)'
   def tail(s):return s[s.index('class SatelliteBase'):].split(suffix,1)[1]
   assert tail(text)==tail(source)
   assert report['mapping'][0]['physical_sfp']==ports[0] and report['mapping'][0]['role']=='upstream'
   assert not report['hardware_admitted'] and not report['ethernet_mac_implemented']
   reports.append(report);count+=1
for rev,ports in [('v2.1',(0,1)),('v1.1',(1,1)),('v1.1',(3,)),('v2.1',(True,)),('bad',(1,)),('v2.1',()),('v2.1',[1,2]),(None,(1,))]:
 try:prepare(source,hw_rev=rev,ports=ports)
 except ValueError:pass
 else:raise AssertionError('bad selection accepted')
 count+=1
mutated=source.replace('for i in range(3)]','for i in range(2)]')
try:prepare(mutated,hw_rev='v1.1',ports=(1,2))
except ValueError:pass
else:raise AssertionError('changed source accepted')
count+=1
if os.environ.get('SPC_FORCE_FAILURE'):assert prepare(source)[0]!=source
out=pathlib.Path(os.environ['BUILD_ARTIFACTS']);(out/'port-mappings.json').write_text(json.dumps(reports,indent=2)+'\n')
r={'status':'TEXT_ONLY_EXPLICIT_PORT_COPY_PASS','controls':count,'ordered_port_cases':len(reports),'source_sha256':hashlib.sha256(source.encode()).hexdigest(),'migen_elaborated':False,'physical_mapping_verified':False,'hardware_access':False,'firmware_built':False}
(out/'port-copy-report.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
