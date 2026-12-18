from conductor.core.ids import new_id


def test_format_uniqueness_and_order() -> None:
    ids = [new_id() for _ in range(5000)]
    assert all(len(i) == 26 for i in ids)
    assert len(set(ids)) == 5000
    assert ids == sorted(ids)  # monotonic, including many ids in the same millisecond
