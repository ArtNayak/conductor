from pathlib import Path

import pytest

from conductor.core.redact import redact, register_secret_value


@pytest.mark.parametrize(
    "text",
    [
        "key sk-abcdef123456",
        "tok hf_abcdefgh1234",
        "k AIzaSyA-abcdefgh12",
        "k gsk_abcdefgh1234",
        "Authorization: Basic dXNlcjpwYXNz",
        "header Bearer abc.def-ghi",
        "mail me@example.com now",
    ],
)
def test_patterns(text: str) -> None:
    out = redact(text)
    assert "[REDACTED]" in out
    assert not any(s in out for s in ("abcdef", "dXNlcj", "example.com"))


def test_home_secret_and_nesting() -> None:
    register_secret_value("per-launch-secret-0123")
    home = str(Path.home())
    out = redact({"a": [f"{home}/x", ("per-launch-secret-0123",)], "n": 1})
    assert out == {"a": ["~/x", ("[REDACTED]",)], "n": 1}
