# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, TypeAlias, TypedDict

__all__ = ["CopyFromNamespaceParams", "CopyFromNamespaceConfig"]


class CopyFromNamespaceConfig(TypedDict, total=False):
    """Configuration for copying documents from another namespace."""

    source_namespace: Required[str]
    """The namespace to copy documents from."""

    source_api_key: str
    """(Optional) An API key for the organization containing the source namespace.

    Omit to copy from the same organization.
    """

    source_region: str
    """(Optional) The region of the source namespace, e.g.

    `aws-us-east-1`. Omit to copy from the same region.
    """


CopyFromNamespaceParams: TypeAlias = Union[str, CopyFromNamespaceConfig]
