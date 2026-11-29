#!/usr/bin/env python3
"""Build the editable LaTeX CV and atomically update the website PDF."""
import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUTPUT = ROOT / 'pdf' / 'CV_ChaerinMin.pdf'
STATE = Path.home() / 'Library' / 'Caches' / 'ChaerinCV'
ENGINE = Path.home() / 'Library' / 'Application Support' / 'ChaerinCV' / 'bin' / 'tectonic'

def signature():
    h = hashlib.sha256()
    for path in sorted(HERE.glob('*.tex')):
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest()

def build(if_changed=False):
    STATE.mkdir(parents=True, exist_ok=True)
    with (STATE / 'build.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        stamp = STATE / 'source.sha256'
        current = signature()
        if if_changed and OUTPUT.is_file() and stamp.exists() and stamp.read_text() == current:
            return
        engine = os.environ.get('TECTONIC') or (str(ENGINE) if ENGINE.is_file() else shutil.which('tectonic'))
        if not engine:
            raise SystemExit('Run: python3 cv/watch.py install')
        # Retry if a save happens during compilation; never publish a partial build.
        for attempt in range(5):
            current = signature()
            with tempfile.TemporaryDirectory(prefix='chaerin-cv-') as temp:
                subprocess.run([engine, str(HERE / 'cv.tex'), '--outdir', temp], cwd=HERE, check=True)
                pdf = Path(temp) / 'cv.pdf'
                if not pdf.is_file() or not pdf.read_bytes().startswith(b'%PDF-'):
                    raise RuntimeError('LaTeX did not produce a valid PDF; previous CV preserved.')
                if signature() != current:
                    continue
                OUTPUT.parent.mkdir(exist_ok=True)
                fd, staged = tempfile.mkstemp(prefix='.cv-', suffix='.pdf', dir=OUTPUT.parent)
                try:
                    with os.fdopen(fd, 'wb') as stream:
                        stream.write(pdf.read_bytes())
                    os.chmod(staged, 0o644)
                    os.replace(staged, OUTPUT)
                finally:
                    if os.path.exists(staged):
                        os.unlink(staged)
                stamp.write_text(current)
                print('Updated:', OUTPUT, flush=True)
                return
        raise RuntimeError('CV kept changing during compilation; save again to retry.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--if-changed', action='store_true')
    build(parser.parse_args().if_changed)
