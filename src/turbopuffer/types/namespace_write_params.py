# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, TypedDict

from .._types import Omit, SequenceNotStr
from .id_param import IDParam
from .row_param import RowParam
from ..types.custom import Filter
from .columns_param import ColumnsParam
from .distance_metric import DistanceMetric
from .encryption_param import EncryptionParam
from .sharding_config_param import ShardingConfigParam
from .attribute_schema_param import AttributeSchemaParam
from .copy_from_namespace_params import CopyFromNamespaceParams
from .branch_from_namespace_params import BranchFromNamespaceParams

__all__ = ["NamespaceWriteParams", "PatchByFilter"]


class NamespaceWriteParams(TypedDict, total=False):
    namespace: str

    branch_from_namespace: BranchFromNamespaceParams
    """Creates an instant, copy-on-write clone of another namespace.

    The destination namespace must be empty. After branching, writes to either
    namespace don't affect the other.
    """

    copy_from_namespace: CopyFromNamespaceParams
    """Copies all documents from another namespace into this one.

    The destination namespace must be empty. Either the name of a namespace in the
    same organization and region, or a configuration object to copy from another
    organization or region.
    """

    create_namespace: bool
    """
    If `true`, ensures the namespace is created, even if the request writes no
    documents. Creating an empty namespace requires the `id` type to be declared in
    `schema`. If `false`, a namespace is never created, and a 404 is returned if it
    does not exist. If omitted, a namespace is created by the first request that
    writes documents.
    """

    delete_by_filter: Union[Filter, Omit]
    """Deletes every document that matches this filter.

    Uses the same syntax as `filters` in a query. Applied before any other write
    operations in the same request. `delete_condition` doesn't apply to it.
    """

    delete_by_filter_allow_partial: bool
    """
    If `true`, a `delete_by_filter` that matches more than the maximum number of
    documents (see https://turbopuffer.com/docs/limits) deletes up to that maximum,
    and sets `rows_remaining` in the response if more documents may match. Repeat
    the request to delete the rest. If `false`, such a request fails and deletes
    nothing.
    """

    delete_condition: Union[Filter, Omit]
    """
    A condition evaluated against the current value of each document targeted by a
    delete write. Only documents that pass the condition are deleted.
    """

    deletes: SequenceNotStr[IDParam]
    """The IDs of documents to delete."""

    disable_backpressure: bool
    """
    Disables write throttling (HTTP 429 responses) when a namespace's unindexed data
    exceeds its limit, such as during initial data loading or bulk updates. While
    over the limit, strongly consistent queries fail, so use eventual consistency
    instead, which searches only part of the unindexed data.
    """

    distance_metric: DistanceMetric
    """A function used to calculate vector similarity."""

    encryption: EncryptionParam
    """The encryption configuration for a namespace."""

    patch_by_filter: PatchByFilter
    """Sets the attributes in `patch` on every document that matches `filters`.

    Applied after `delete_by_filter` but before any other write operations in the
    same request.
    """

    patch_by_filter_allow_partial: bool
    """
    If `true`, a `patch_by_filter` that matches more than the maximum number of
    documents (see https://turbopuffer.com/docs/limits) patches up to that maximum,
    and sets `rows_remaining` in the response if more documents may match. Repeat
    the request to patch the rest. If `false`, such a request fails and patches
    nothing.
    """

    patch_columns: ColumnsParam
    """Documents to patch, in a columnar format.

    Like `upsert_columns`, but only the specified attributes are written. Patches to
    IDs that don't exist are ignored. Vector attributes and embedding sources can't
    be patched.
    """

    patch_condition: Union[Filter, Omit]
    """
    A condition evaluated against the current value of each document targeted by a
    patch write. Only documents that pass the condition are patched.
    """

    patch_rows: Iterable[RowParam]
    """Documents to patch, in a row-based format.

    Like `upsert_rows`, but only the specified attributes are written. Patches to
    IDs that don't exist are ignored. Vector attributes and embedding sources can't
    be patched.
    """

    return_affected_ids: bool
    """
    If true, return the IDs of affected rows (deleted, patched, upserted) in the
    response. For filtered and conditional writes, only IDs for writes that
    succeeded will be included.
    """

    schema: Dict[str, AttributeSchemaParam]
    """The schema of the attributes attached to the documents."""

    sharding: ShardingConfigParam
    """
    Configuration for namespace sharding, which partitions a namespace's documents
    across multiple internal shards to scale indexing and query throughput beyond a
    single machine. Sharding can only be configured on a namespace's inaugural
    write, and cannot be added to or changed on an existing namespace.
    """

    upsert_columns: ColumnsParam
    """Documents to upsert, in a columnar format.

    Existing documents with matching IDs are overwritten entirely. Use
    `patch_columns` to update only specific attributes.
    """

    upsert_condition: Union[Filter, Omit]
    """
    A condition evaluated against the current value of each document targeted by an
    upsert write. Only documents that pass the condition are upserted.
    """

    upsert_rows: Iterable[RowParam]
    """Documents to upsert, in a row-based format.

    Each row has an `id` and any number of other attributes. Existing documents with
    matching IDs are overwritten entirely. Use `patch_rows` to update only specific
    attributes. If the namespace has vector attributes, every document must include
    all of them.
    """


class PatchByFilter(TypedDict, total=False):
    """Sets the attributes in `patch` on every document that matches `filters`.

    Applied after `delete_by_filter` but before any other write operations in the same request.
    """

    filters: Required[Filter]
    """Filter by attributes. Same syntax as the query endpoint."""

    patch: Required[Dict[str, object]]
    """The attributes to set on each matching document, mapped to their new values.

    Vector attributes and embedding sources can't be patched.
    """
