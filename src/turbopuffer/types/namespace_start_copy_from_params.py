# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .encryption_param import EncryptionParam

__all__ = ["NamespaceStartCopyFromParams"]


class NamespaceStartCopyFromParams(TypedDict, total=False):
    namespace: str

    source_namespace: Required[str]
    """The namespace to copy documents from."""

    dest_encryption: EncryptionParam
    """(Optional) The encryption configuration for the destination namespace."""

    source_api_key: str
    """(Optional) An API key for the organization containing the source namespace.

    Omit to copy from the same organization.
    """

    source_region: str
    """(Optional) The region of the source namespace, e.g.

    `aws-us-east-1`. Omit to copy from the same region.
    """
