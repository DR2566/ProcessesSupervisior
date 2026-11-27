import sys
from subprocess import Popen, PIPE

from processessupervisor.processes_supervisor import ProcessesSupervisor


def echo(text: str) -> None:
    print(text, flush=True)


def main() -> int:
    commands = [
        ("never_ending", ["python", "./test_programs/never_ending.py"]),
    ]

    processes = [
        (name, Popen(cmd, stdout=PIPE, stderr=PIPE, start_new_session=True))
        for name, cmd in commands
    ]

    ProcessesSupervisor(processes, echo).supervise()
    return 0


if __name__ == "__main__":
    sys.exit(main())
