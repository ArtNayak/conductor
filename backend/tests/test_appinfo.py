from conductor.core import appinfo


def test_constants() -> None:
    assert appinfo.DISPLAY_NAME == "Conductor"
    assert appinfo.APP_ID.count(".") >= 2
    assert appinfo.VERSION.count(".") == 2
