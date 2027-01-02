from __future__ import annotations

import os
import copy
import pickle
from typing import Any, Dict, List, Callable, Optional
from typing_extensions import assert_type

import httpx2
import pytest

from turbopuffer import Turbopuffer, AsyncTurbopuffer
from tests.respx2 import MockRouter
from turbopuffer.types import Row, NamespaceQueryResponse
from turbopuffer._compat import PYDANTIC_V1, model_copy
from turbopuffer._models import construct_type
from turbopuffer.types.row import RowDict

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")
api_key = "tpuf_A1..."

_BILLING = {"billable_logical_bytes_queried": 256, "billable_logical_bytes_returned": 128}
_PERFORMANCE = {
    "approx_namespace_size": 3,
    "cache_hit_ratio": 1.0,
    "cache_temperature": "hot",
    "exhaustive_search_count": 0,
    "query_execution_ms": 2,
    "server_total_ms": 4,
}
_ROWS: List[Dict[str, Any]] = [
    {"id": 1, "vector": [0.1, 0.2], "$dist": 0.05, "title": "alpha"},
    {"id": "doc-2", "$dist": 0.12, "count": 42},
]
_QUERY: Dict[str, Any] = {"rows": _ROWS, "billing": _BILLING, "performance": _PERFORMANCE}


def _construct(payload: Dict[str, Any]) -> NamespaceQueryResponse:
    return construct_type(type_=NamespaceQueryResponse, value=copy.deepcopy(payload))  # type: ignore[return-value]


def _rows_built(resp: object) -> bool:
    return "rows" in object.__getattribute__(resp, "__dict__")


class TestRawRows:
    @pytest.mark.respx(base_url=base_url)
    def test_query(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_QUERY))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.namespace("ns").query(rank_by=("id", "asc"))

        assert_type(resp.raw_rows, Optional[List[RowDict]])
        assert resp.raw_rows == _ROWS
        assert all(type(row) is dict for row in resp.raw_rows or [])
        assert _rows_built(resp) is PYDANTIC_V1

        assert resp.rows is not None
        assert _rows_built(resp)
        assert all(isinstance(row, Row) for row in resp.rows)
        assert resp.rows[0].id == 1
        assert resp.rows[0].vector == [0.1, 0.2]
        assert resp.rows[0]["$dist"] == 0.05
        assert resp.rows[1].vector is None
        assert resp.rows[1]["count"] == 42

        # building `rows` leaves `raw_rows` untouched
        assert resp.raw_rows == _ROWS
        assert resp.performance.client_total_ms >= 0

    @pytest.mark.respx(base_url=base_url)
    def test_multi_query(self, respx_mock: MockRouter) -> None:
        payload = {
            "results": [{"rows": _ROWS}, {"aggregations": {"count": 2}}],
            "billing": _BILLING,
            "performance": _PERFORMANCE,
        }
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=payload))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.namespace("ns").multi_query(queries=[{"rank_by": ("id", "asc")}])

        assert resp.results[0].raw_rows == _ROWS
        assert _rows_built(resp.results[0]) is PYDANTIC_V1
        assert resp.results[0].rows is not None
        assert resp.results[0].rows[0].id == 1
        assert resp.results[1].raw_rows is None
        assert resp.results[1].rows is None
        assert resp.results[1].aggregations == {"count": 2}

    @pytest.mark.respx(base_url=base_url)
    async def test_async_query(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_QUERY))
        async with AsyncTurbopuffer(base_url=base_url, api_key=api_key, http_client=httpx2.AsyncClient()) as client:
            resp = await client.namespace("ns").query(rank_by=("id", "asc"))

        assert resp.raw_rows == _ROWS
        assert resp.rows is not None
        assert resp.rows[1].id == "doc-2"

    @pytest.mark.respx(base_url=base_url)
    async def test_async_multi_query(self, respx_mock: MockRouter) -> None:
        payload = {
            "results": [{"rows": _ROWS}, {"rows": []}, {"aggregations": {"count": 2}}],
            "billing": _BILLING,
            "performance": _PERFORMANCE,
        }
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=payload))
        async with AsyncTurbopuffer(base_url=base_url, api_key=api_key, http_client=httpx2.AsyncClient()) as client:
            resp = await client.namespace("ns").multi_query(
                queries=[
                    {"rank_by": ("id", "asc")},
                    {"rank_by": ("id", "asc")},
                    {"aggregate_by": {"count": ("Count",)}},
                ]
            )

        assert [result.raw_rows for result in resp.results] == [_ROWS, [], None]
        assert _rows_built(resp.results[0]) is PYDANTIC_V1
        assert resp.results[0].rows is not None
        assert resp.results[0].rows[0].id == 1
        assert resp.results[2].aggregations == {"count": 2}

    def test_without_rows(self) -> None:
        resp = _construct({"aggregations": {"count": 10}, "billing": _BILLING, "performance": _PERFORMANCE})
        assert resp.raw_rows is None
        assert resp.rows is None
        assert resp.aggregations == {"count": 10}

    def test_empty_rows(self) -> None:
        resp = _construct({**_QUERY, "rows": []})
        assert resp.raw_rows == []
        assert resp.rows == []

    def test_strict_response_validation(self) -> None:
        # client timings are normally filled in after parsing, but strict validation requires them
        client_performance = {
            "client_total_ms": 1.0,
            "client_compress_ms": 0.0,
            "client_response_ms": None,
            "client_body_read_ms": None,
            "client_deserialize_ms": 0.0,
        }
        payload = {**_QUERY, "performance": {**_PERFORMANCE, **client_performance}}
        with Turbopuffer(base_url=base_url, api_key=api_key, _strict_response_validation=True) as client:
            resp = client._process_response_data(
                data=payload,
                cast_to=NamespaceQueryResponse,
                response=httpx2.Response(200, request=httpx2.Request("POST", f"{base_url}/v2/namespaces/ns/query")),
            )

        assert resp.rows is not None
        assert isinstance(resp.rows[0], Row)
        # Derived from the validated models: v1 coerces the numeric ID to a
        # string for the ID union, unlike v2. raw_rows mirrors the model.
        assert resp.raw_rows == [
            {"id": "1" if PYDANTIC_V1 else 1, "vector": [0.1, 0.2], "$dist": 0.05, "title": "alpha"},
            {"id": "doc-2", "$dist": 0.12, "count": 42},
        ]


class TestLazyRows:
    """Every way of reading a response's fields sees `rows`, even before it's accessed."""

    def test_serialization(self) -> None:
        expected = _construct(_QUERY)
        assert expected.rows is not None

        serializers: List[Callable[[NamespaceQueryResponse], object]] = [
            lambda r: r.to_dict(),
            lambda r: r.model_dump(),
            lambda r: r.to_json(),
            lambda r: r.model_dump_json(),
        ]
        for serialize in serializers:
            resp = _construct(_QUERY)
            assert _rows_built(resp) is PYDANTIC_V1
            assert serialize(resp) == serialize(expected)

        assert _construct(_QUERY).to_dict()["rows"] == _ROWS

    def test_equality(self) -> None:
        assert _construct(_QUERY) == _construct(_QUERY)
        assert _construct(_QUERY) != _construct({**_QUERY, "rows": _ROWS[:1]})

    def test_repr(self) -> None:
        assert "rows=[Row(id=1" in repr(_construct(_QUERY))

    def test_copy_and_pickle(self) -> None:
        clones: List[Callable[[NamespaceQueryResponse], NamespaceQueryResponse]] = [
            copy.copy,
            copy.deepcopy,
            model_copy,
            lambda r: pickle.loads(pickle.dumps(r)),
        ]
        for clone in clones:
            resp = clone(_construct(_QUERY))
            assert resp.rows is not None
            assert resp.rows[0].id == 1
            assert resp.raw_rows == _ROWS

    def test_assign_before_access(self) -> None:
        resp = _construct(_QUERY)
        resp.rows = []
        assert resp.rows == []
        assert resp.to_dict()["rows"] == []

    def test_other_attributes(self) -> None:
        resp = _construct(_QUERY)
        assert resp.billing.billable_logical_bytes_queried == 256
        assert resp.performance.cache_temperature == "hot"
        assert _rows_built(resp) is PYDANTIC_V1
        with pytest.raises(AttributeError):
            resp.missing  # type: ignore[attr-defined]  # noqa: B018
