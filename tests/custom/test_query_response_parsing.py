from __future__ import annotations

import os
import copy
from typing import Any

import httpx2
import pytest

from turbopuffer import Turbopuffer, AsyncTurbopuffer, APIResponseValidationError
from tests.respx2 import MockRouter
from turbopuffer.types import Row
from turbopuffer._models import construct_type
from turbopuffer.lib.query_response import try_fast_construct_response
from turbopuffer.types.namespace_query_response import NamespaceQueryResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")
api_key = "tpuf_A1..."

_BILLING = {
    "billable_logical_bytes_queried": 256,
    "billable_logical_bytes_returned": 128,
}
_PERFORMANCE = {
    "cache_hit_ratio": 1.0,
    "cache_temperature": "hot",
    "exhaustive_search_count": 0,
    "query_execution_ms": 2,
    "query_time_ms": 3,
    "server_total_ms": 4,
}
_SAMPLE_ROWS: list[dict[str, Any]] = [
    {"id": 1, "vector": [0.1, 0.2], "$dist": 0.05, "title": "alpha"},
    {"id": "doc-2", "$dist": 0.12, "count": 42},
    {"id": 3, "vector": None, "$dist": 0.25},
]
_QUERY_PAYLOAD: dict[str, Any] = {
    "rows": _SAMPLE_ROWS,
    "billing": _BILLING,
    "performance": _PERFORMANCE,
}
_MULTI_QUERY_PAYLOAD: dict[str, Any] = {
    "results": [
        {"rows": _SAMPLE_ROWS[:2]},
        {"aggregations": {"total": 3}},
    ],
    "billing": _BILLING,
    "performance": _PERFORMANCE,
}


class TestFastRowConstruction:
    def test_matches_construct_type_and_does_not_mutate_input(self) -> None:
        raw = copy.deepcopy(_QUERY_PAYLOAD)
        snapshot = copy.deepcopy(raw)

        fast = try_fast_construct_response(cast_to=NamespaceQueryResponse, data=raw)
        expected = construct_type(type_=NamespaceQueryResponse, value=snapshot)

        assert raw == snapshot
        assert isinstance(fast, NamespaceQueryResponse)
        assert isinstance(expected, NamespaceQueryResponse)
        assert fast.rows is not None and expected.rows is not None
        assert len(fast.rows) == len(expected.rows)

        for got, want in zip(fast.rows, expected.rows, strict=True):
            assert isinstance(got, Row)
            assert got == want
            assert got.id == want.id
            assert got.vector == want.vector
            assert got["$dist"] == want["$dist"]
            assert "$dist" in got
            assert len(got) == len(want)
            assert got.model_fields_set == want.model_fields_set
            assert got.to_dict() == want.to_dict()

    @pytest.mark.respx(base_url=base_url)
    def test_query_default_model_rows(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_QUERY_PAYLOAD))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.namespace("ns").query(rank_by=("id", "asc"))

        assert resp.rows is not None
        assert all(isinstance(r, Row) for r in resp.rows)
        assert resp.rows[0].id == 1
        assert resp.rows[0].vector == [0.1, 0.2]
        assert resp.rows[0]["$dist"] == 0.05
        assert resp.rows[0]["title"] == "alpha"
        assert resp.rows[1].id == "doc-2"
        assert resp.rows[1].vector is None
        assert "vector" not in resp.rows[1].model_fields_set
        assert "vector" in resp.rows[2].model_fields_set
        assert resp.billing.billable_logical_bytes_queried == 256
        assert resp.performance.client_total_ms >= 0
        assert resp.performance.client_deserialize_ms >= 0

    @pytest.mark.respx(base_url=base_url)
    def test_query_aggregation_only_without_rows(self, respx_mock: MockRouter) -> None:
        payload = {"aggregations": {"count": 10}, "billing": _BILLING, "performance": _PERFORMANCE}
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=payload))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.namespace("ns").query(aggregate_by={"count": ("Count",)})

        assert resp.rows is None
        assert resp.aggregations == {"count": 10}

    @pytest.mark.respx(base_url=base_url)
    def test_multi_query_default_model_rows(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_MULTI_QUERY_PAYLOAD))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.namespace("ns").multi_query(queries=[{"rank_by": ("id", "asc")}])

        assert len(resp.results) == 2
        assert resp.results[0].rows is not None
        assert all(isinstance(r, Row) for r in resp.results[0].rows)
        assert resp.results[0].rows[0].id == 1
        assert resp.results[1].rows is None
        assert resp.results[1].aggregations == {"total": 3}

    def test_strict_response_validation_still_validates(self) -> None:
        bad_payload = {
            "rows": [{"id": ["not-an-id"]}],
            "billing": _BILLING,
            "performance": _PERFORMANCE,
        }
        with Turbopuffer(
            base_url=base_url,
            api_key=api_key,
            default_namespace="ns",
            _strict_response_validation=True,
        ) as client:
            with pytest.raises(APIResponseValidationError):
                client._process_response_data(
                    data=bad_payload,
                    cast_to=NamespaceQueryResponse,
                    response=httpx2.Response(
                        200,
                        json=bad_payload,
                        request=httpx2.Request("POST", f"{base_url}/v2/namespaces/ns/query"),
                    ),
                )


class TestRowsFormatDict:
    @pytest.mark.respx(base_url=base_url)
    def test_sync_query_dict_rows(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_QUERY_PAYLOAD))
        with Turbopuffer(base_url=base_url, api_key=api_key, rows_format="dict") as client:
            resp = client.namespace("ns").query(rank_by=("id", "asc"))

        assert resp.rows == _SAMPLE_ROWS
        assert all(type(r) is dict for r in resp.rows or [])
        assert resp.billing.billable_logical_bytes_queried == 256
        assert resp.performance.client_total_ms >= 0

    @pytest.mark.respx(base_url=base_url)
    def test_with_options_rows_format_dict(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_QUERY_PAYLOAD))
        with Turbopuffer(base_url=base_url, api_key=api_key) as client:
            resp = client.with_options(rows_format="dict").namespace("ns").query(rank_by=("id", "asc"))

        assert resp.rows == _SAMPLE_ROWS
        assert all(type(r) is dict for r in resp.rows or [])

    @pytest.mark.respx(base_url=base_url)
    def test_sync_multi_query_dict_rows(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_MULTI_QUERY_PAYLOAD))
        with Turbopuffer(base_url=base_url, api_key=api_key, rows_format="dict") as client:
            resp = client.namespace("ns").multi_query(queries=[{"rank_by": ("id", "asc")}])

        assert resp.results[0].rows == _SAMPLE_ROWS[:2]
        assert all(type(r) is dict for r in resp.results[0].rows or [])
        assert resp.results[1].aggregations == {"total": 3}

    @pytest.mark.respx(base_url=base_url)
    async def test_async_query_and_multi_query_dict_rows(self, respx_mock: MockRouter) -> None:
        respx_mock.post("/v2/namespaces/ns/query").mock(
            side_effect=[
                httpx2.Response(200, json=_QUERY_PAYLOAD),
                httpx2.Response(200, json=_MULTI_QUERY_PAYLOAD),
            ]
        )
        async with AsyncTurbopuffer(
            base_url=base_url,
            api_key=api_key,
            http_client=httpx2.AsyncClient(),
            rows_format="dict",
        ) as client:
            ns = client.namespace("ns")
            q = await ns.query(rank_by=("id", "asc"))
            mq = await ns.multi_query(queries=[{"rank_by": ("id", "asc")}])

        assert q.rows == _SAMPLE_ROWS
        assert all(type(r) is dict for r in q.rows or [])
        assert mq.results[0].rows == _SAMPLE_ROWS[:2]
        assert all(type(r) is dict for r in mq.results[0].rows or [])
