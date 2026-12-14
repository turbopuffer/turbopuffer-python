import datetime
from typing import Any, Dict, List

import pytest

from turbopuffer import omit, not_given
from turbopuffer.lib import json
from turbopuffer.lib.vector import b64encode_vector
from turbopuffer._utils._transform import transform, async_transform
from turbopuffer.types.namespace_write_params import NamespaceWriteParams


@pytest.mark.parametrize("use_async", [False, True], ids=["sync", "async"])
async def test_write_transform_passes_rows_through(use_async: bool) -> None:
    rows: List[Dict[str, Any]] = [{"id": i, "title": f"doc {i}"} for i in range(3)]
    body = {"upsert_rows": rows, "distance_metric": omit, "schema": not_given}

    if use_async:
        result: Any = await async_transform(body, NamespaceWriteParams)
    else:
        result = transform(body, NamespaceWriteParams)

    assert result == {"upsert_rows": rows}
    # Rows without vectors aren't copied.
    assert all(a is b for a, b in zip(result["upsert_rows"], rows, strict=True))
    # The caller's body is untouched.
    assert body["distance_metric"] is omit


def test_write_transform_encodes_vectors_without_mutating_rows() -> None:
    row: Dict[str, Any] = {"id": 1, "vector": [0.5, 1.5], "title": "doc"}

    result: Any = transform({"upsert_rows": [row]}, NamespaceWriteParams)

    assert result == {"upsert_rows": [{"id": 1, "vector": b64encode_vector([0.5, 1.5]), "title": "doc"}]}
    assert row["vector"] == [0.5, 1.5]


def test_dumps_strips_nested_omitted_values() -> None:
    when = datetime.datetime(2026, 1, 2, 3, 4, 5)
    body = {
        "upsert_rows": [{"id": 1, "title": omit, "when": when}],
        "nested": {"a": not_given, "b": (1, {"c": omit})},
    }

    assert json.loads(json.dumps(body)) == {
        "upsert_rows": [{"id": 1, "when": when.isoformat()}],
        "nested": {"b": [1, {}]},
    }


def test_dumps_still_raises_for_unserializable_values() -> None:
    with pytest.raises(TypeError):
        json.dumps({"a": object()})
