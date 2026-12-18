import pytest

from conductor.core.errors import AppError, register


def test_problem_body() -> None:
    err = AppError("storage.disk_full", "need 2 GB", {"free_gb": 1})
    assert err.problem("01ABC") == {
        "type": "https://conductor.local/errors/storage.disk_full",
        "title": "Not enough free disk space",
        "status": 507,
        "code": "storage.disk_full",
        "detail": "need 2 GB",
        "details": {"free_gb": 1},
        "request_id": "01ABC",
    }


def test_unknown_code_is_500() -> None:
    assert AppError("nope.never").status == 500


def test_register_is_idempotent_but_rejects_conflict() -> None:
    register("tests.thing", 400, "Thing")
    register("tests.thing", 400, "Thing")
    with pytest.raises(ValueError, match="already registered"):
        register("tests.thing", 409, "Thing")
