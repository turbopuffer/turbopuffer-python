"""Demonstrates problems with PR #293. Not intended to merge."""

from __future__ import annotations

import os
from typing import Any

import httpx2
import pytest

from turbopuffer import Turbopuffer
from tests.respx2 import MockRouter

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")
api_key = "tpuf_A1..."

_PAYLOAD: dict[str, Any] = {
    "rows": [{"id": 1, "vector": [0.1, 0.2], "$dist": 0.05, "title": "alpha"}],
    "billing": {"billable_logical_bytes_queried": 256, "billable_logical_bytes_returned": 128},
    "performance": {
        "cache_hit_ratio": 1.0,
        "cache_temperature": "hot",
        "exhaustive_search_count": 0,
        "query_execution_ms": 2,
        "query_time_ms": 3,
        "server_total_ms": 4,
    },
}


@pytest.mark.respx(base_url=base_url)
def test_dict_rows_support_typed_attribute_access(respx_mock: MockRouter) -> None:
    # Type checks cleanly: `rows` is `Optional[List[Row]]`, and `Row.id` is declared.
    respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_PAYLOAD))
    with Turbopuffer(base_url=base_url, api_key=api_key, rows_format="dict") as client:
        resp = client.namespace("ns").query(rank_by=("id", "asc"))
    assert resp.rows is not None
    assert resp.rows[0].id == 1


@pytest.mark.respx(base_url=base_url)
def test_dict_rows_response_serializes_cleanly(respx_mock: MockRouter) -> None:
    respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=_PAYLOAD))
    with Turbopuffer(base_url=base_url, api_key=api_key, rows_format="dict") as client:
        resp = client.namespace("ns").query(rank_by=("id", "asc"))
    # pytest is configured with `filterwarnings = ["error"]`, so a serializer warning fails here.
    resp.to_dict()


@pytest.mark.respx(base_url=base_url)
def test_default_model_rows_serialize_integral_vectors(respx_mock: MockRouter) -> None:
    # Default `rows_format="model"`: today, validation coerces [1, 2] to [1.0, 2.0].
    payload = {**_PAYLOAD, "rows": [{"id": 1, "vector": [1, 2]}]}
    respx_mock.post("/v2/namespaces/ns/query").mock(return_value=httpx2.Response(200, json=payload))
    with Turbopuffer(base_url=base_url, api_key=api_key) as client:
        resp = client.namespace("ns").query(rank_by=("id", "asc"))
    assert resp.rows is not None
    assert resp.rows[0].vector == [1.0, 2.0]
    resp.to_dict()
