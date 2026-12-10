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
    with samples.open('a') as f:
        f.write(json.dumps({'elapsed_seconds': time.monotonic()-started,
                            'processes': [rows[pid] for pid in sorted(owned) if pid in rows]})+'\n')
    if time.monotonic()-started >= 900:
        timed_out = True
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
(out/'diagnostic_result.json').write_text(json.dumps(result, indent=2)+'\n')
raise SystemExit(124 if timed_out else process.returncode)
