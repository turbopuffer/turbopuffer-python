from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, List, Optional, cast
from typing_extensions import override

from .._compat import PYDANTIC_V1
from .._models import BaseModel, construct_type

if TYPE_CHECKING:
    # imported only for type checking because `types` imports this module
    from ..types.row import RowDict

__all__ = ["RowsResponse"]

_RAW_ROWS = "_raw_rows"


class RowsResponse(BaseModel):
    """Base class for responses with a `rows` field of documents.

    Builds the `Row` models in `rows` only when `rows` is first accessed, and exposes
    the rows as decoded from the response body through `raw_rows`. Building a `Row`
    for each of thousands of rows costs several times more than decoding the response,
    so callers that only need plain dictionaries can skip it entirely by reading
    `raw_rows` instead of `rows`.
    """

    if TYPE_CHECKING:
        # declared by the generated subclass
        rows: Optional[List[Any]]

    @property
    def raw_rows(self) -> Optional[List[RowDict]]:
        """The documents that matched the query, as plain dictionaries.

        Holds the same documents as `rows`, but as decoded from the response body
        instead of as `Row` models, which makes it much cheaper for large result sets.
        Treat the dictionaries as read-only: when lazy rows are available, they're
        shared with the response and `rows` is built from them on first access.
        With Pydantic v1 or strict response validation, derive dictionaries from
        the eagerly constructed `Row` models instead.
        """
        # V1 constructs rows eagerly and has no Pydantic private-state slot.
        private = None if PYDANTIC_V1 else self.__pydantic_private__
        if private is not None:
            raw = private.get(_RAW_ROWS)
            if raw is not None:
                return cast("List[RowDict]", raw)

        # this response wasn't built by `construct()`, e.g. with strict response
        # validation enabled, so derive the dictionaries from the models
        rows = self.rows
        if rows is None:
            return None
        return [cast("RowDict", row.to_dict()) for row in rows]

    @classmethod
    @override
    def construct(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        _fields_set: Optional[set[str]] = None,
        **values: object,
    ) -> Any:
        raw = values.get("rows")
        if PYDANTIC_V1 or type(raw) is not list:
            return super().construct(_fields_set, **values)

        del values["rows"]
        m = super().construct(_fields_set, **values)

        # leave `rows` out of the instance's fields until it's first accessed
        fields = cast(Dict[str, Any], object.__getattribute__(m, "__dict__"))
        fields.pop("rows", None)
        m.__pydantic_fields_set__.add("rows")
        object.__setattr__(m, "__pydantic_private__", {_RAW_ROWS: raw})
        return m

    if not TYPE_CHECKING and not PYDANTIC_V1:
        # Only v2 uses lazy rows; v1 has no BaseModel.__getattr__ to delegate to.
        # type checkers would otherwise allow access to any attribute

        def __getattribute__(self, name: str) -> Any:
            # Pydantic serializes, compares, copies, and pickles models through their
            # `__dict__`, so build `rows` before handing it out.
            if name == "__dict__":
                fields = object.__getattribute__(self, "__dict__")
                if "rows" not in fields:
                    _build_rows(self, fields)
                return fields
            return object.__getattribute__(self, name)

        def __getattr__(self, name: str) -> Any:
            # only called when normal lookup fails, which for `rows` means it hasn't
            # been built yet
            if name == "rows":
                return self.__dict__["rows"]
            return super().__getattr__(name)


def _build_rows(response: RowsResponse, fields: Dict[str, Any]) -> None:
    private = cast(Optional[Dict[str, Any]], object.__getattribute__(response, "__pydantic_private__"))
    raw = private.get(_RAW_ROWS) if private is not None else None
    if raw is None:
        fields["rows"] = None
        return

    rows_type = type(response).model_fields["rows"].annotation
    fields["rows"] = construct_type(value=raw, type_=rows_type)
