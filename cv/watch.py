#!/usr/bin/env python3
"""Install, stop, or inspect the local save-to-PDF LaunchAgent."""
import argparse
import hashlib
import io
import os
from pathlib import Path
import plistlib
import subprocess
import sys
import tarfile
import urllib.request

HERE = Path(__file__).resolve().parent
LABEL = 'io.github.chaerinmin.cv'
PLIST = Path.home() / 'Library' / 'LaunchAgents' / (LABEL + '.plist')
SUPPORT = Path.home() / 'Library' / 'Application Support' / 'ChaerinCV'
ENGINE = SUPPORT / 'bin' / 'tectonic'
URL = 'https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.17.0/tectonic-0.17.0-aarch64-apple-darwin.tar.gz'
SHA256 = 'a3f1cac7c5678f01661a92212f58480ae3b0634115d880dbc59e2953ded45667'
DOMAIN = 'gui/' + str(os.getuid())

def install():
    if sys.platform != 'darwin' or os.uname().machine != 'arm64':
        raise SystemExit('This installer targets the current Apple Silicon Mac.')
    if not ENGINE.exists():
        data = urllib.request.urlopen(URL, timeout=120).read()
        if hashlib.sha256(data).hexdigest() != SHA256:
            raise SystemExit('Tectonic download checksum mismatch.')
        with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
            member = next(m for m in archive.getmembers() if Path(m.name).name == 'tectonic' and m.isfile())
            ENGINE.parent.mkdir(parents=True, exist_ok=True)
            ENGINE.write_bytes(archive.extractfile(member).read())
        ENGINE.chmod(0o755)
    subprocess.run([sys.executable, str(HERE / 'build.py')], check=True)
    SUPPORT.mkdir(parents=True, exist_ok=True)
    log = SUPPORT / 'build.log'
    config = {
        'Label': LABEL,
        'ProgramArguments': [sys.executable, str(HERE / 'build.py'), '--if-changed'],
        'WorkingDirectory': str(HERE),
        'RunAtLoad': True,
        'WatchPaths': [str(HERE)] + [str(p) for p in sorted(HERE.glob('*.tex'))],
        'ThrottleInterval': 2,
        'StandardOutPath': str(log),
        'StandardErrorPath': str(log),
        'ProcessType': 'Background',
    }
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['launchctl', 'bootout', DOMAIN + '/' + LABEL], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with PLIST.open('wb') as stream:
        plistlib.dump(config, stream)
    subprocess.run(['launchctl', 'bootstrap', DOMAIN, str(PLIST)], check=True)
    print('Watching LaTeX saves:', HERE)
    print('Build log:', log)

def stop():
    subprocess.run(['launchctl', 'bootout', DOMAIN + '/' + LABEL], check=False)
    if PLIST.exists():
        PLIST.unlink()
    print('CV auto-build stopped. Source and PDF retained.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['install', 'stop', 'status'])
    action = parser.parse_args().action
    if action == 'install':
        install()
    elif action == 'stop':
        stop()
    else:
        subprocess.run(['launchctl', 'print', DOMAIN + '/' + LABEL], check=True)
