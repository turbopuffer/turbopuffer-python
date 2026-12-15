# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["NamespaceListOperationsParams"]


class NamespaceListOperationsParams(TypedDict, total=False):
    namespace: str

    cursor: str
    """Pass next_cursor from the previous response to retrieve the next page."""

    page_size: int
    """The maximum number of operations to return per page."""
