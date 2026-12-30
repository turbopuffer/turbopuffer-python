"""Iterables like generators serialize as JSON arrays wherever they are in a
request body, and requests resend them intact on retries."""

from typing import Any, Dict, List, Iterator, Optional

import httpx2
import pytest

from tests import respx2 as respx
from turbopuffer import Turbopuffer, AsyncTurbopuffer, omit
from tests.conftest import api_key, base_url
from turbopuffer.lib import json

WRITE_OK_BODY = {
    "billing": {
        "billable_logical_bytes_written": 0,
        "billable_logical_bytes_returned": 0,
    },
    "message": "OK",
    "rows_affected": 2,
    "status": "OK",
}


def _gen(items: List[Any]) -> Iterator[Any]:
    return (item for item in items)


def test_dumps_serializes_iterables_anywhere() -> None:
    body = {
        "patch_columns": {"id": _gen([1, 2]), "tags": [iter(["a"]), map(str.upper, ["b"])]},
        "upsert_rows": [{"id": 3, "vector": _gen([0.5, 1.5])}],
        "queries": _gen([{"rank_by": ("id", "asc"), "top_k": 1}]),
        "ids": range(2),
        "set": {7},
        "keys": {"x": 1}.keys(),
    }

    assert json.loads(json.dumps(body)) == {
        "patch_columns": {"id": [1, 2], "tags": [["a"], ["B"]]},
        "upsert_rows": [{"id": 3, "vector": [0.5, 1.5]}],
        "queries": [{"rank_by": ["id", "asc"], "top_k": 1}],
        "ids": [0, 1],
        "set": [7],
        "keys": ["x"],
    }


def test_dumps_keeps_consumed_generators_when_stripping_omitted() -> None:
    # The nested `Omit` comes after the generator, so the first attempt consumes
    # the generator before failing and `dumps` retries without the `Omit`.
    body = {"a": _gen([1, _gen([2, 3])]), "b": {"c": omit, "d": _gen([4])}}

    assert json.loads(json.dumps(body)) == {"a": [1, [2, 3]], "b": {"d": [4]}}


@pytest.mark.parametrize("omit_position", [None, 0, 2])
def test_dumps_reuses_generator_across_rows(omit_position: Optional[int]) -> None:
    tags = _gen(["a", "b"])
    rows: List[Dict[str, Any]] = [{"id": 1, "tags": tags}, {"id": 2, "tags": tags}]
    expected: List[Dict[str, Any]] = [{"id": 1, "tags": ["a", "b"]}, {"id": 2, "tags": ["a", "b"]}]
    if omit_position is not None:
        rows.insert(omit_position, {"id": 3, "tags": omit})
        expected.insert(omit_position, {"id": 3})

    assert json.loads(json.dumps({"patch_rows": rows})) == {"patch_rows": expected}


def test_dumps_raises_for_iterable_that_fails_partway() -> None:
    # Retrying after the nested `Omit` would otherwise send what's left of it.
    def failing() -> Iterator[int]:
        yield 1
        raise ValueError("boom")

    with pytest.raises(Exception) as exc_info:
        json.dumps({"a": failing(), "b": {"c": omit}})

    # meteorjson wraps the error, and the stdlib encoder doesn't.
    err: Optional[BaseException] = exc_info.value
    while err is not None and not isinstance(err, ValueError):
        err = err.__cause__
    assert err is not None and str(err) == "boom"


def test_dumps_still_raises_for_unserializable_values_in_iterables() -> None:
    with pytest.raises(TypeError):
        json.dumps({"a": _gen([object()])})


def _request_bodies(route: Any) -> List[Dict[str, Any]]:
    return [json.loads(call.request.content) for call in route.calls]


@respx.mock
def test_sync_write_resends_generators_on_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("turbopuffer._base_client.BaseClient._calculate_retry_timeout", lambda *_args: 0.0)  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    route = respx.post(f"{base_url}/v2/namespaces/test").mock(
        side_effect=[httpx2.Response(500, json={}), httpx2.Response(200, json=WRITE_OK_BODY)]
    )

    http_client = httpx2.Client(transport=httpx2.HTTPTransport())
    client = Turbopuffer(base_url=base_url, api_key=api_key, http_client=http_client, max_retries=1)
    client.namespace("test").write(
        patch_columns={"id": ["0007", "0008"], "memo": _gen(["a", "b"])},
        patch_rows=_gen([{"id": "0009", "tags": _gen(["x"])}]),
    )

    expected = {
        "patch_columns": {"id": ["0007", "0008"], "memo": ["a", "b"]},
        "patch_rows": [{"id": "0009", "tags": ["x"]}],
    }
    assert _request_bodies(route) == [expected, expected]


@respx.mock
async def test_async_write_resends_generators_on_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("turbopuffer._base_client.BaseClient._calculate_retry_timeout", lambda *_args: 0.0)  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    route = respx.post(f"{base_url}/v2/namespaces/test").mock(
        side_effect=[httpx2.Response(500, json={}), httpx2.Response(200, json=WRITE_OK_BODY)]
    )

    http_client = httpx2.AsyncClient(transport=httpx2.AsyncHTTPTransport())
    async with AsyncTurbopuffer(base_url=base_url, api_key=api_key, http_client=http_client, max_retries=1) as client:
        await client.namespace("test").write(
            upsert_columns={"id": [1, 2], "vector": [[0.5], [1.5]], "title": _gen(["a", "b"])},
        )

    bodies = _request_bodies(route)
    assert len(bodies) == 2
    assert bodies[0] == bodies[1]
    assert bodies[0]["upsert_columns"]["title"] == ["a", "b"]
