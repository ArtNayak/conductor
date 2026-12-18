"""ULID generation (stdlib only): 48-bit ms timestamp + 80 random bits, Crockford base32."""

import secrets
import threading
import time

_ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
_lock = threading.Lock()
_last_ms = -1
_last_rand = 0


def _encode(value: int, length: int) -> str:
    return "".join(_ALPHABET[(value >> (5 * i)) & 31] for i in reversed(range(length)))


def new_id() -> str:
    """Return a 26-char ULID; ids from one process sort in creation order, even within a ms."""
    global _last_ms, _last_rand  # noqa: PLW0603 - monotonic state is process-wide by design
    with _lock:
        ms = time.time_ns() // 1_000_000
        if ms <= _last_ms:
            ms = _last_ms
            _last_rand += 1  # same ms (or clock stepped back): bump to stay monotonic
            if _last_rand >= 1 << 80:
                ms, _last_rand = ms + 1, secrets.randbits(80)
        else:
            _last_rand = secrets.randbits(80)
        _last_ms = ms
        return _encode(ms, 10) + _encode(_last_rand, 16)
