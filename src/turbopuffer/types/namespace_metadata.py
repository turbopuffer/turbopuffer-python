# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .encryption import Encryption
from .pinning_config import PinningConfig
from .sharding_config import ShardingConfig
from .attribute_schema_config import AttributeSchemaConfig

__all__ = ["NamespaceMetadata", "Index", "IndexIndexUpToDate", "IndexIndexUpdating", "Pinning", "PinningStatus"]


class IndexIndexUpToDate(BaseModel):
    """Every document in the namespace is indexed."""

    status: Literal["up-to-date"]


class IndexIndexUpdating(BaseModel):
    """Some documents are in the write-ahead log and haven't been indexed yet."""

    status: Literal["updating"]

    unindexed_bytes: int
    """
    The number of bytes in the namespace that are in the write-ahead log but have
    not yet been indexed.
    """

    unindexed_rows: int
    """The number of rows in the write-ahead log that have not yet been indexed."""


Index: TypeAlias = Union[IndexIndexUpToDate, IndexIndexUpdating]


class PinningStatus(BaseModel):
    """Operational status for a pinned namespace."""

    ready_replicas: int
    """The number of replicas that are warm and serving traffic."""

    replicas: int
    """The number of running replicas for the namespace.

    Replicas are billed once running, even before they finish warming their caches
    and become ready to serve traffic. This count is updated independently and may
    briefly disagree with the other status fields.
    """

    updated_at: datetime
    """The timestamp of the latest pinning status snapshot."""

    utilization: float
    """
    Aggregate utilization for the pinned namespace, reported as a value between 0.0
    and 1.0.
    """


class Pinning(PinningConfig):
    """
    Configuration for namespace pinning, along with the current status of the pinned namespace.
    """

    status: Optional[PinningStatus] = None
    """Operational status for a pinned namespace."""


class NamespaceMetadata(BaseModel):
    """
    Metadata about a namespace: its schema, size, timestamps, index status, and configuration.
    """

    approx_logical_bytes: int
    """The approximate number of logical bytes in the namespace."""

    approx_row_count: int
    """The approximate number of rows in the namespace."""

    created_at: datetime
    """The timestamp when the namespace was created."""

    encryption: Encryption
    """The encryption configuration for a namespace."""

    index: Index
    """The state of the namespace's index."""

    schema_: Dict[str, AttributeSchemaConfig] = FieldInfo(alias="schema")
    """The schema of the namespace."""

    updated_at: datetime
    """
    The timestamp of the last write or schema change to the namespace, whichever is
    later.
    """

    last_write_at: Optional[datetime] = None
    """The timestamp of the last write to the namespace."""

    pinning: Optional[Pinning] = None
    """
    Configuration for namespace pinning, along with the current status of the pinned
    namespace.
    """

    read_only: Optional[bool] = None
    """Whether document and schema writes are rejected. Omitted when `false`."""

    sharding: Optional[ShardingConfig] = None
    """
    Configuration for namespace sharding, which partitions a namespace's documents
    across multiple internal shards to scale indexing and query throughput beyond a
    single machine. Sharding can only be configured on a namespace's inaugural
    write, and cannot be added to or changed on an existing namespace.
    """
