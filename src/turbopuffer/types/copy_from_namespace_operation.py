# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel
from .copy_from_namespace_operation_result import CopyFromNamespaceOperationResult

__all__ = ["CopyFromNamespaceOperation", "Running", "Finished"]


class Running(BaseModel):
    """The copy is still in progress."""

    start_time: datetime
    """The time at which the operation started."""

    status: Literal["running"]

    token: Optional[str] = None
    """The token to use when polling the operation."""

    progress: Optional[str] = None
    """A freeform description of the operation's progress.

    May be absent, and its format may change.
    """

    progress_percent: Optional[float] = None
    """A best-effort estimation of the percentage of work completed, from 0 to 100.

    May not be present.
    """

    type: Optional[str] = None
    """The kind of operation. Always copy_from_namespace for copies."""


class Finished(BaseModel):
    """The copy has finished, successfully or not."""

    finish_time: datetime
    """The time at which the operation finished."""

    result: CopyFromNamespaceOperationResult
    """The result of the copy."""

    start_time: datetime
    """The time at which the operation started."""

    status: Literal["finished"]

    token: Optional[str] = None
    """The token to use when polling the operation."""

    type: Optional[str] = None
    """The kind of operation. Always copy_from_namespace for copies."""


CopyFromNamespaceOperation: TypeAlias = Annotated[Union[Running, Finished], PropertyInfo(discriminator="status")]
