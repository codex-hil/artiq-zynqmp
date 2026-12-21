# SPDX-License-Identifier: LGPL-3.0-or-later
"""HP-side bounded collection of one owned Dell fallback build, with file hashes."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import time


def collect(unit, remote, destination):
    assert remote.startswith('/srv/nvme-fast-1/vivado-work/kasli-')
    assert str(destination.resolve()).startswith('/srv/hp-data/lab-build-artifacts/dell-fallback/')
    destination.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    status = ''
    ssh = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', 'dell-build']
    while time.monotonic()-started < 1800:
        command = shlex.join(['systemctl', '--user', 'show', unit, '-p', 'ActiveState', '-p', 'SubState',
                              '-p', 'ExecMainStatus', '-p', 'CPUUsageNSec', '-p', 'MemoryPeak'])
        q = subprocess.run([*ssh, command], capture_output=True, text=True, timeout=30)
        status = q.stdout
        if q.returncode == 0 and any(s in status for s in ['ActiveState=failed', 'SubState=exited', 'ActiveState=inactive']):
            break
        time.sleep(30)
    (destination/'systemd-final.txt').write_text(status)
    transfers = {}
    for name in ['artifacts', 'console.log', 'finished.json', 'started.json', 'input-manifest.json',
                 'artifact-manifest.json', 'activity.json', 'candidate-binding.json']:
        q = subprocess.run(['scp', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-r',
                            'dell-build:'+remote+'/'+name, str(destination)],
                           capture_output=True, text=True, timeout=300)
        transfers[name] = {'exit_code': q.returncode, 'stderr': q.stderr[-1000:]}
    complete = all(x['exit_code'] == 0 for x in transfers.values())
    verified = False
    if complete:
        manifest = json.loads((destination/'artifact-manifest.json').read_text())
        artifacts = destination/'artifacts'
        actual = {str(p.relative_to(artifacts)) for p in artifacts.rglob('*') if p.is_file() and not p.is_symlink()}
        assert actual == set(manifest), 'Artifact file set mismatch'
        for name, digest in manifest.items():
            path = artifacts/name
            assert path.resolve().is_relative_to(artifacts.resolve()) and not path.is_symlink()
            assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, 'Artifact hash mismatch: '+name
        verified = True
    result = {'transfers': transfers, 'all_files_transferred': complete, 'artifact_hashes_verified': verified,
              'collected_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'scope': 'Collection integrity only; build outcome requires finished receipt and independent review.'}
    (destination.parent/'collection-result.json').write_text(json.dumps(result, indent=2)+'\n')
    if not verified:
        raise RuntimeError('Build collection incomplete or unverified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('unit')
    parser.add_argument('remote')
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    collect(args.unit, args.remote, args.destination)
