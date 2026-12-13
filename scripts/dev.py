"""Task runner (stdlib only). Usage: uv run python scripts/dev.py <command>."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PENDING = {"backend": "P1-01", "shell": "P0-04", "openapi": "P1-02", "icons": "P0-08"}


def run(*cmd: str) -> int:
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=ROOT, check=False).returncode  # noqa: S603


def py(*args: str) -> int:
    return run(sys.executable, "-m", *args)


def test(extra: list[str]) -> int:
    return py("pytest", *extra)


def licences() -> int:
    return run(sys.executable, "scripts/licence_gate.py")


def check() -> int:
    steps = [
        lambda: py("ruff", "check", "."),
        lambda: py("ruff", "format", "--check", "."),
        lambda: py("mypy"),
        lambda: test([]),
        licences,
    ]
    for step in steps:
        if code := step():
            return code
    return 0


def main(argv: list[str]) -> int:
    cmd, extra = (argv[0] if argv else "check"), argv[1:]
    if cmd == "check":
        return check()
    if cmd == "test":
        return test(extra)
    if cmd == "licences":
        return licences()
    if cmd in PENDING:
        print(f"{cmd}: not yet implemented ({PENDING[cmd]})")
        return 0
    print(f"unknown command {cmd!r}; try: check, test, licences, {', '.join(PENDING)}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
