# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .custom import Expr, Filter, GroupBy, AggregateBy
from .._types import SequenceNotStr
from .limit_param import LimitParam
from .distance_metric import DistanceMetric
from .vector_encoding import VectorEncoding
from .rerank_model_params import RerankModelParams
from .include_attributes_param import IncludeAttributesParam

__all__ = ["NamespaceQueryParams", "Consistency", "ConsistencyStrong", "ConsistencyEventual", "Limit"]


class NamespaceQueryParams(TypedDict, total=False):
    namespace: str

    aggregate_by: Dict[str, AggregateBy]
    """
    Aggregations to compute over all documents in the namespace that match the
    filters.
    """

    compute_attributes: Dict[str, Expr]
    """Computes additional values on documents returned by a query.

    Each key is the name of the computed attribute; each value is an expression
    describing how to compute it.
    """

    consistency: Consistency
    """The consistency level for a query."""

    distance_metric: DistanceMetric
    """A function used to calculate vector similarity."""

    exclude_attributes: SequenceNotStr[str]
    """List of attribute names to exclude from the response.

    All other attributes will be included in the response.
    """

    filters: Filter
    """Exact filters for attributes to refine search results for.

    Think of it as a SQL WHERE clause.
    """

    group_by: Iterable[GroupBy]
    """
    Groups documents by the specified attributes (the "group key") before computing
    aggregates. Aggregates are computed separately for each group.
    """

    include_attributes: IncludeAttributesParam
    """Whether to include attributes in the response."""

    limit: Limit
    """Limits the documents returned.

    Either a total, or an object that can also limit how many documents share the
    same attribute values. With a model `rerank_by`, sets how many candidates to
    retrieve before reranking.
    """

    max_distance: float
    """Maximum vector distance for returned results (inclusive).

    Documents with a distance greater than `max_distance` are excluded. Supported
    only in v2 vector queries.
    """

    offset: int
    """Number of documents to skip before returning results.

    Supported only in v2 queries with an explicit `rank_by` and `top_k` or `limit`.
    """

    rank_by: object
    """How to rank the documents in the namespace."""

    rerank_by: RerankModelParams
    """Rerank retrieved candidates with a model."""

    top_k: int
    """Alias for `limit.total`. The number of results to return."""

    vector_encoding: VectorEncoding
    """The encoding to use for vectors in the response. Defaults to `float`."""


class ConsistencyStrong(TypedDict, total=False):
    """Strong consistency.

    Requires a round-trip to object storage to fetch the latest writes.
    """

    level: Required[Literal["strong"]]


class ConsistencyEventual(TypedDict, total=False):
    """Eventual consistency.

    Does not require a round-trip to object storage, but may not see the latest writes.
    """

    level: Required[Literal["eventual"]]

    max_staleness_seconds: int
    """
    How long the query may reuse the node's cached view of the namespace before
    refreshing it from object storage. Defaults to 60.
    """


Consistency: TypeAlias = Union[ConsistencyStrong, ConsistencyEventual]

Limit: TypeAlias = Union[int, LimitParam]
