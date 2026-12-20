"""Scrub secrets, home paths and emails from log text and error details (ADR-0028)."""

import re
from pathlib import Path
from typing import Any

_PATTERNS = [
    re.compile(r"(?i)(authorization\s*[:=]\s*)\S+(?:\s+\S+)?"),
    re.compile(r"(?i)\bbearer\s+[\w.~+/=-]+"),
    re.compile(r"\bsk-[\w-]{8,}"),
    re.compile(r"\bhf_[A-Za-z0-9]{8,}"),
    re.compile(r"\bAIza[\w-]{8,}"),
    re.compile(r"\bgsk_[A-Za-z0-9]{8,}"),
    re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
]
_MIN_SECRET_LEN = 8
_secrets: set[str] = set()


def register_secret_value(value: str) -> None:
    """Scrub this exact value wherever it appears (per-launch secret, keychain values)."""
    if len(value) >= _MIN_SECRET_LEN:  # shorter values would shred ordinary text
        _secrets.add(value)


def redact(value: Any) -> Any:
    """Return `value` with sensitive strings replaced; recurses into dicts, lists and tuples."""
    if isinstance(value, str):
        for secret in _secrets:
            value = value.replace(secret, "[REDACTED]")
        for p in _PATTERNS:
            value = p.sub(lambda m: (m.group(1) if m.re.groups else "") + "[REDACTED]", value)
        home = str(Path.home())
        return value.replace(home, "~").replace(home.replace("\\", "/"), "~")
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return type(value)(redact(v) for v in value)
    return value
