"""AppError and the code registry (docs/specs/ERROR_CODES.md). Modules register their own codes."""

from typing import Any

_REGISTRY: dict[str, tuple[int, str]] = {}


def register(code: str, status: int, title: str) -> None:
    """Declare an error code; re-registering with different values is a bug."""
    if _REGISTRY.setdefault(code, (status, title)) != (status, title):
        raise ValueError(f"error code {code!r} already registered differently")


for _code, _status, _title in [
    ("auth.invalid_secret", 401, "Missing or invalid secret"),
    ("request.validation", 422, "Request failed validation"),
    ("request.not_found", 404, "Resource not found"),
    ("request.conflict", 409, "Conflicting state"),
    ("internal.unexpected", 500, "Unexpected error"),
    ("net.host_not_allowed", 403, "Outbound request blocked"),
    ("net.unreachable", 503, "Network unreachable"),
    ("net.rate_limited", 429, "Rate limited by upstream"),
    ("secrets.unavailable", 503, "Secret store unavailable"),
    ("storage.migration_failed", 500, "Database migration failed"),
    ("storage.disk_full", 507, "Not enough free disk space"),
    ("jobs.not_cancellable", 409, "Job cannot be cancelled"),
]:
    register(_code, _status, _title)


class AppError(Exception):
    def __init__(
        self, code: str, detail: str | None = None, details: dict[str, Any] | None = None
    ) -> None:
        super().__init__(code if detail is None else f"{code}: {detail}")
        self.code = code
        self.detail = detail
        self.details = details or {}

    @property
    def status(self) -> int:
        return _REGISTRY.get(self.code, (500, ""))[0]

    @property
    def title(self) -> str:
        return _REGISTRY.get(self.code, (500, "Unexpected error"))[1]

    def problem(self, request_id: str) -> dict[str, Any]:
        """RFC 9457 body (API_CONVENTIONS.md). `details` must be redacted by the caller."""
        body: dict[str, Any] = {
            "type": f"https://conductor.local/errors/{self.code}",
            "title": self.title,
            "status": self.status,
            "code": self.code,
            "request_id": request_id,
        }
        if self.detail is not None:
            body["detail"] = self.detail
        if self.details:
            body["details"] = self.details
        return body
