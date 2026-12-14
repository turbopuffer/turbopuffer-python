# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from .row import Row
from .._models import BaseModel
from ..lib.rows import RowsResponse
from .query_billing import QueryBilling
from .aggregation_group import AggregationGroup
from .query_performance import QueryPerformance

__all__ = ["NamespaceMultiQueryResponse", "Result"]


class Result(RowsResponse):
    """The result of a query, or of one subquery of a multi-query.

    With `aggregate_by`, `aggregations` maps each aggregation's label to its value. With `group_by` as well, `aggregation_groups` holds one object per group instead, with its group key and the value of each aggregation.
    """

    aggregation_groups: Optional[List[AggregationGroup]] = None
    """One object per group, sorted by group key.

    Only present when both `aggregate_by` and `group_by` are set.
    """

    aggregations: Optional[Dict[str, object]] = None
    """Maps the label of each aggregation in `aggregate_by` to its computed value.

    Only present when `aggregate_by` is set without `group_by`.
    """

    rows: Optional[List[Row]] = None
    """The documents that matched the query, ordered by `rank_by`.

    Only present when `rank_by` is set.
    """


class NamespaceMultiQueryResponse(BaseModel):
    """The result of a multi-query."""

    billing: QueryBilling
    """The billing information for a query."""

    performance: QueryPerformance
    """The performance information for a query."""

    results: List[Result]
    """The results of each subquery, in the same order as `queries`.

    With `rerank_by`, a single result combining the subqueries' rows.
    """
