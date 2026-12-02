from __future__ import annotations

from typing import Any, cast
from typing_extensions import Literal

from .._compat import PYDANTIC_V1
from .._models import BaseModel, construct_type
from ..types.row import Row
from ..types.namespace_query_response import NamespaceQueryResponse
from ..types.namespace_multi_query_response import Result, NamespaceMultiQueryResponse

RowsFormat = Literal["model", "dict"]

_ROW_NEW = Row.__new__
_OBJECT_SETATTR = object.__setattr__


def _construct_row_v2(raw: dict[str, Any]) -> Row:
    fields_set = set(raw)
    extra = raw.copy()
    d: dict[str, Any] = {"vector": extra.pop("vector", None)}
    if "id" in extra:
        d["id"] = extra.pop("id")
    m = _ROW_NEW(Row)
    _OBJECT_SETATTR(m, "__dict__", d)
    _OBJECT_SETATTR(m, "__pydantic_private__", None)
    _OBJECT_SETATTR(m, "__pydantic_extra__", extra)
    _OBJECT_SETATTR(m, "__pydantic_fields_set__", fields_set)
    return m


def _construct_row_v1(raw: dict[str, Any]) -> Row:
    fields_set = set(raw)
    d = raw.copy()
    if "vector" not in d:
        d["vector"] = None
    m = _ROW_NEW(Row)
    _OBJECT_SETATTR(m, "__dict__", d)
    m._init_private_attributes()  # type: ignore
    _OBJECT_SETATTR(m, "__fields_set__", fields_set)
    return m


_construct_row = _construct_row_v1 if PYDANTIC_V1 else _construct_row_v2


def _set_field(model: BaseModel, name: str, value: object) -> None:
    model.__dict__[name] = value
    if PYDANTIC_V1:
        model.__fields_set__.add(name)  # type: ignore[attr-defined]
    else:
        model.__pydantic_fields_set__.add(name)


def _build_rows(raw_rows: object, *, rows_as_dicts: bool) -> object:
    if not isinstance(raw_rows, list):
        return raw_rows
    raw_list = cast("list[Any]", raw_rows)
    if rows_as_dicts:
        return raw_list
    return [_construct_row(cast("dict[str, Any]", r)) if isinstance(r, dict) else r for r in raw_list]


def _construct_query_response(data: dict[str, Any], *, rows_as_dicts: bool) -> NamespaceQueryResponse:
    if "rows" not in data:
        return cast(NamespaceQueryResponse, construct_type(type_=NamespaceQueryResponse, value=data))
    without_rows = {k: v for k, v in data.items() if k != "rows"}
    resp = cast(NamespaceQueryResponse, construct_type(type_=NamespaceQueryResponse, value=without_rows))
    _set_field(resp, "rows", _build_rows(data["rows"], rows_as_dicts=rows_as_dicts))
    return resp


def _construct_result(data: dict[str, Any], *, rows_as_dicts: bool) -> Result:
    if "rows" not in data:
        return cast(Result, construct_type(type_=Result, value=data))
    without_rows = {k: v for k, v in data.items() if k != "rows"}
    result = cast(Result, construct_type(type_=Result, value=without_rows))
    _set_field(result, "rows", _build_rows(data["rows"], rows_as_dicts=rows_as_dicts))
    return result


def _construct_multi_query_response(data: dict[str, Any], *, rows_as_dicts: bool) -> NamespaceMultiQueryResponse:
    raw_results = data.get("results")
    if not isinstance(raw_results, list):
        return cast(NamespaceMultiQueryResponse, construct_type(type_=NamespaceMultiQueryResponse, value=data))
    without_results = {k: v for k, v in data.items() if k != "results"}
    resp = cast(NamespaceMultiQueryResponse, construct_type(type_=NamespaceMultiQueryResponse, value=without_results))
    results_list = cast("list[Any]", raw_results)
    results: list[Any] = [
        _construct_result(cast("dict[str, Any]", r), rows_as_dicts=rows_as_dicts) if isinstance(r, dict) else r
        for r in results_list
    ]
    _set_field(resp, "results", results)
    return resp


def try_fast_construct_response(*, cast_to: object, data: object, rows_as_dicts: bool = False) -> object | None:
    if not isinstance(data, dict):
        return None
    if cast_to is NamespaceQueryResponse:
        return _construct_query_response(cast("dict[str, Any]", data), rows_as_dicts=rows_as_dicts)
    if cast_to is NamespaceMultiQueryResponse:
        return _construct_multi_query_response(cast("dict[str, Any]", data), rows_as_dicts=rows_as_dicts)
    return None
