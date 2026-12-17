# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .operation_result import OperationResult
from .operation_summary import OperationSummary

__all__ = ["Operation"]


class Operation(OperationSummary):
    """The current status of an asynchronous operation and its result once finished."""

    result: Optional[OperationResult] = None
    """The result of the operation. Present only when the status is finished."""
