import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from licence_gate import violations


def pkg(name: str, licence: str) -> dict[str, str]:
    return {"Name": name, "Version": "1", "License": licence}


def test_allows_permissive_and_flags_copyleft() -> None:
    ok = [pkg("a", "MIT License"), pkg("b", "Apache Software License"), pkg("c", "BSD-3-Clause")]
    bad = [pkg("d", "GNU Affero General Public License v3 (AGPLv3)"), pkg("e", "GPL")]
    bad.append(pkg("f", "UNKNOWN"))
    assert violations(ok) == []
    assert [v.split(":")[0].split()[0] for v in violations(bad)] == ["d", "e", "f"]
