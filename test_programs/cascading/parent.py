import os
import signal
import sys
from subprocess import PIPE, Popen

popen = Popen(
    [sys.executable, "./test_programs/cascading/child.py"],
    stdout=PIPE,
    stderr=PIPE,
)


def signal_handler(signum, frame):
    print("Parent received signal. Waiting for child...", flush=True)
    out, err = popen.communicate()
    print(f"Child stdout: {out!r}", flush=True)
    print(f"Child stderr: {err!r}", flush=True)
    print(f"Child returncode: {popen.returncode}", flush=True)
    sys.exit(0)


signal.signal(signal.SIGTERM, signal_handler)
signal.pause()