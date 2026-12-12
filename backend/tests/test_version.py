import subprocess
import sys

import conductor


def test_module_prints_version() -> None:
    out = subprocess.run(
        [sys.executable, "-m", "conductor"], capture_output=True, text=True, check=True
    )
    assert out.stdout.strip() == conductor.__version__
