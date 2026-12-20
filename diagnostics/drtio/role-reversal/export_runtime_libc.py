# SPDX-License-Identifier: LGPL-3.0-or-later
"""Export exact public system libc for offline symbol attribution, no process memory."""
import hashlib,json,os,pathlib,shutil
out=pathlib.Path(os.environ['BUILD_ARTIFACTS']);src=pathlib.Path('/lib/x86_64-linux-gnu/libc.so.6').resolve();data=src.read_bytes()
shutil.copyfile(src,out/'libc.so.6')
(out/'libc-metadata.json').write_text(json.dumps({'source':str(src),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'scope':'Installed public system library only; no process memory/environment','hardware_access':False},indent=2)+'\n')
