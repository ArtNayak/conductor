"""Fail if a runtime dependency has a licence outside the ADR-0015 allowlist."""

import json
import re
import subprocess
import sys

ALLOWED = re.compile(
    r"MIT|BSD|Apache|ISC|MPL|PSF|Python Software Foundation|Zlib|Unlicense|Public Domain|CC0",
    re.IGNORECASE,
)
# Qt is LGPL via dynamic linking; it is not a Python dependency, so nothing else is exempt.


def runtime_packages() -> list[str]:
    out = subprocess.run(
        ["uv", "export", "--no-dev", "--no-hashes", "--no-emit-project", "--quiet"],  # noqa: S607
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    matches = (re.match(r"([A-Za-z0-9_.-]+)==", line) for line in out.splitlines())
    return [m.group(1) for m in matches if m]


def violations(licences: list[dict[str, str]]) -> list[str]:
    return [
        f"{p['Name']} {p['Version']}: {p['License']}"
        for p in licences
        if not ALLOWED.search(p["License"]) or re.search(r"\bA?GPL\b", p["License"])
    ]


def main() -> int:
    names = runtime_packages()
    if not names:
        print("licences: no runtime dependencies")
        return 0
    out = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "piplicenses", "--format=json", "--packages", *names],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    bad = violations(json.loads(out))
    for line in bad:
        print(f"licences: FORBIDDEN {line}")
    print(f"licences: {len(names)} runtime packages checked, {len(bad)} forbidden")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
