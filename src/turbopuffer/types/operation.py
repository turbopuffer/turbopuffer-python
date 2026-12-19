# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .operation_result import OperationResult

__all__ = ["Operation"]


class Operation(BaseModel):
    """The current status of an asynchronous operation in a namespace."""

    token: str
    """The token to use when polling the operation."""

    status: Literal["running", "finished"]
    """The last recorded status. Finished operations may have succeeded or failed."""

    type: str
    """The kind of operation, such as copy_from_namespace or recall.

    New types may be added in the future.
    """

    finish_time: Optional[datetime] = None
    """The time at which the operation finished. Only present for finished operations."""

    progress: Optional[str] = None
    """A freeform description of the operation's progress.

    Only running operations may include this field, and its format may change.
    """

    progress_percent: Optional[float] = None
    """An estimate of the percentage of work completed, from 0 to 100.

    Only some running operations report this field. Check `status` to determine
    whether the operation has finished.
    """

    result: Optional[OperationResult] = None
    """The result of the operation.

    Only included when polling a finished operation by token.
    """

    start_time: Optional[datetime] = None
    """The time at which the operation started."""
