import inspect
from pathlib import Path


def read_text():
    caller_frame = inspect.stack()[1]
    caller_path = Path(caller_frame.filename).resolve()
    with open(f"{str(caller_path).rstrip(caller_path.name)}input.txt", "r") as f:
        return [l.strip() for l in f.readlines()]
