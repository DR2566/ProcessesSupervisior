import sys
from subprocess import Popen, PIPE

from processessupervisor.processes_supervisor import ProcessesSupervisor


def echo(text: str) -> None:
    print(text, flush=True)


def main() -> int:
    commands = [
        ("never_ending", ["python", "./test_programs/never_ending.py"]),
        ("ret_val_42", ["python", "./test_programs/ret_val_42.py"]),
        # ("parent", ["python", "./test_programs/cascading/parent.py"])
        ("disobedient", ["python", "./test_programs/disobedient.py"])
    ]

    processes = [
        (name, Popen(cmd, stdout=PIPE, stderr=PIPE, start_new_session=True))
        for name, cmd in commands
    ]

    ProcessesSupervisor(echo).supervise(processes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
