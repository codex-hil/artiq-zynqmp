# SPDX-License-Identifier: LGPL-3.0-or-later
"""Bounded Vivado diagnostic; observe only own descendant processes, no hardware."""
import json
import os
from pathlib import Path
import signal
import subprocess
import time

out = Path(os.environ['BUILD_ARTIFACTS'])
command = ['vivado', '-mode', 'batch', '-nojournal', '-log', str(out/'vivado.log'),
           '-source', 'synthesize_fixture_traced.tcl']
started = time.monotonic()
process = subprocess.Popen(command, start_new_session=True)
samples = out/'process_samples.jsonl'
timed_out = False
while process.poll() is None:
    rows = {}
    for path in Path('/proc').iterdir():
        if not path.name.isdigit():
            continue
        try:
            stat = (path/'stat').read_text()
            fields = stat[stat.rindex(')')+2:].split()
            rows[int(path.name)] = {'pid': int(path.name), 'ppid': int(fields[1]),
                'state': fields[0], 'cpu_ticks': int(fields[11])+int(fields[12]),
                'rss_pages': int(fields[21]), 'comm': (path/'comm').read_text().strip(),
                'wchan': (path/'wchan').read_text().strip()}
        except (OSError, ValueError, IndexError):
            continue
    owned = {process.pid}
    while True:
        expanded = owned | {pid for pid, row in rows.items() if row['ppid'] in owned}
        if expanded == owned:
            break
        owned = expanded
    for pid in owned:
        if pid not in rows:
            continue
        rows[pid]['threads'] = []
        try:
            for task in (Path('/proc')/str(pid)/'task').iterdir():
                try:
                    stat = (task/'stat').read_text()
                    fields = stat[stat.rindex(')')+2:].split()
                    rows[pid]['threads'].append({'tid': int(task.name), 'state': fields[0],
                        'cpu_ticks': int(fields[11])+int(fields[12]),
                        'wchan': (task/'wchan').read_text().strip()})
                except (OSError, ValueError, IndexError):
                    pass
        except OSError:
            pass
    # Qualified non-invasive reads: only descendants already bound above.
    for pid in sorted(owned):
        if pid not in rows:
            continue
        for thread in rows[pid].get('threads', []):
            target = Path('/proc')/str(pid)/'task'/str(thread['tid'])/'syscall'
            try:
                thread['syscall'] = target.read_text().strip()
            except OSError as exc:
                thread['syscall_errno'] = exc.errno
        try:
            maps = (Path('/proc')/str(pid)/'maps').read_text()
            dest = out/'own-process-maps'
            dest.mkdir(exist_ok=True)
            (dest/(str(pid)+'.maps')).write_text(maps)
            rows[pid]['maps_artifact'] = str(pid)+'.maps'
        except OSError as exc:
            rows[pid]['maps_errno'] = exc.errno
    with samples.open('a') as f:
        f.write(json.dumps({'elapsed_seconds': time.monotonic()-started,
                            'processes': [rows[pid] for pid in sorted(owned) if pid in rows]})+'\n')
    if time.monotonic()-started >= 900:
        timed_out = True
        # Preserve only bounded diagnostic files from this isolated job's own .Xil.
        import shutil
        manifest = []
        total = 0
        work = Path.cwd().resolve()
        for item in sorted((work/'.Xil').rglob('*')):
            if item.is_symlink() or not item.is_file() or item.suffix.lower() not in {'.log','.rpt','.dcp','.edf','.edn'}:
                continue
            if not item.resolve().is_relative_to(work):
                continue
            size = item.stat().st_size
            row = {'path': str(item.relative_to(work)), 'size': size, 'copied': False}
            if size <= 32*1024*1024 and total+size <= 64*1024*1024:
                dest = out/'intermediate'/item.relative_to(work)
                dest.parent.mkdir(parents=True, exist_ok=True)
                try:
                    shutil.copy2(item, dest)
                    total += size
                    row['copied'] = True
                except OSError as exc:
                    row['error'] = str(exc)
            manifest.append(row)
        (out/'intermediate-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
        os.killpg(process.pid, signal.SIGTERM)
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
        break
    try:
        process.wait(timeout=30)
    except subprocess.TimeoutExpired:
        pass
result = {'exit_code': process.returncode, 'diagnostic_timeout': timed_out,
          'elapsed_seconds': time.monotonic()-started, 'hardware_access': False,
          'observation_scope': 'Own launched Vivado process tree only; no environment or command-line secrets collected'}
import resource
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
result.update(compiler_cpu_seconds=usage.ru_utime+usage.ru_stime,
              compiler_cpu_hours=(usage.ru_utime+usage.ru_stime)/3600,
              largest_child_peak_rss_kib=usage.ru_maxrss,
              accounting_scope='Actual own Vivado descendant child resource usage; RSS is largest process, not sum')
(out/'diagnostic_result.json').write_text(json.dumps(result, indent=2)+'\n')
raise SystemExit(124 if timed_out else process.returncode)
