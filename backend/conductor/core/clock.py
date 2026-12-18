"""Time helpers. Tests replace `time_ns` to control the clock."""

import time
from collections.abc import Callable
from datetime import UTC, datetime

time_ns: Callable[[], int] = time.time_ns


def now_ms() -> int:
    return time_ns() // 1_000_000


def to_iso(ms: int) -> str:
    """Epoch ms -> `2026-11-22T16:20:00.000Z`."""
    return (
        datetime.fromtimestamp(ms / 1000, UTC).strftime("%Y-%m-%dT%H:%M:%S.") + f"{ms % 1000:03d}Z"
    )


def from_iso(s: str) -> int:
    """ISO 8601 (with `Z` or an offset) -> epoch ms."""
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        raise ValueError(f"timestamp has no timezone: {s!r}")
    return round(dt.timestamp() * 1000)
