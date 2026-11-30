import signal
import time


def term_signal_handler(signal, frame):
    # never terminates & still sends non-terminated characters
    print("But I do not want to be terminated !", flush=True)
    while 1:
        print("Let me live", flush=True)
        time.sleep(1)


signal.signal(signal.SIGTERM, term_signal_handler)
signal.pause()
