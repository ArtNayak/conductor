"""Task runner (stdlib only). Usage: uv run python scripts/dev.py <command>."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PENDING = {"backend": "P1-01", "openapi": "P1-02", "icons": "P0-08"}


def run(*cmd: str) -> int:
    print("+", " ".join(cmd), flush=True)
    try:
        return subprocess.run(cmd, cwd=ROOT, check=False).returncode  # noqa: S603
    except FileNotFoundError:
        print(f"{cmd[0]}: not found on PATH")
        return 127


def py(*args: str) -> int:
    return run(sys.executable, "-m", *args)


def test(extra: list[str]) -> int:
    return py("pytest", *extra)


def licences() -> int:
    return run(sys.executable, "scripts/licence_gate.py")


def shell() -> int:
    exe = "conductor.exe" if sys.platform == "win32" else "conductor"
    steps = [
        ("cmake", "-S", "shell", "-B", "build/shell", "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Debug"),
        ("cmake", "--build", "build/shell"),
        (str(ROOT / "build" / "shell" / exe),),
    ]
    for step in steps:
        if code := run(*step):
            return code
    return 0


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
    if cmd == "shell":
        return shell()
    if cmd == "licences":
        return licences()
    if cmd in PENDING:
        print(f"{cmd}: not yet implemented ({PENDING[cmd]})")
        return 0
    print(f"unknown command {cmd!r}; try: check, test, licences, shell, {', '.join(PENDING)}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
