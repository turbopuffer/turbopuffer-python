import pytest

from turbopuffer.types import Row


@pytest.mark.parametrize("name", ["title", "$dist", "copy", "json", "dict", "schema"])
def test_item_access_returns_attribute(name: str) -> None:
    row = Row.from_dict({"id": 1, name: "value"})  # type: ignore[misc]

    assert name in row
    assert row[name] == "value"

    row[name] = "changed"
    assert row[name] == "changed"
    assert row.to_dict()[name] == "changed"


@pytest.mark.parametrize("name", ["title", "copy", "json"])
def test_item_access_without_attribute(name: str) -> None:
    row = Row.from_dict({"id": 1})

    assert name not in row
    with pytest.raises(AttributeError):
        row[name]

    row[name] = "added"
    assert row[name] == "added"
    assert row.to_dict() == {"id": 1, name: "added"}


def test_item_access_to_declared_fields() -> None:
    row = Row.from_dict({"id": 1})

    assert row["id"] == 1
    assert "vector" in row
    assert row["vector"] is None

    row["vector"] = [0.5]
    assert row.vector == [0.5]
