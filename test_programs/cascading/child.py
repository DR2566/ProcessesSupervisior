import signal
import sys
import time


def signal_handler(signum, frame):
    print("Bad child terminated.", flush=True)
    sys.exit(0)


signal.signal(signal.SIGTERM, signal_handler)

while True:
    time.sleep(1)