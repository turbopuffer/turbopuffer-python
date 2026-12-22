# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["RrfParams"]


class RrfParams(TypedDict, total=False):
    """Configuration options for reciprocal rank fusion (RRF)."""

    dedupe_by: SequenceNotStr[str]
    """Attributes to deduplicate and fuse rows by instead of document `id`.

    Every subquery must return these attributes (via `include_attributes` or
    `exclude_attributes`). Each subquery contributes at most once per key, keeping
    the row with the highest single-subquery RRF contribution (breaking ties by
    earlier subquery). Rows with a `null` value for any `dedupe_by` attribute fall
    back to deduplicating by their own `id`.
    """

    rank_constant: int
    """RRF rank constant (`k`). Must be greater than zero. Defaults to `60`."""

    weights: Iterable[float]
    """A positive weight for each subquery, in the same order as `queries`.

    The number of weights must match the number of subqueries. When omitted, every
    subquery has a weight of `1`.
    """
