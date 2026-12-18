import pytest

from conductor.core import clock


def test_iso_roundtrip() -> None:
    assert clock.to_iso(1_764_000_000_123) == "2025-11-24T16:00:00.123Z"
    assert clock.from_iso("2025-11-24T16:00:00.123Z") == 1_764_000_000_123
    assert clock.from_iso("2025-11-24T17:00:00.123+01:00") == 1_764_000_000_123


def test_naive_timestamp_rejected() -> None:
    with pytest.raises(ValueError, match="timezone"):
        clock.from_iso("2025-11-24T16:00:00")


def test_now_ms_uses_injected_clock(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(clock, "time_ns", lambda: 42_000_000)
    assert clock.now_ms() == 42
