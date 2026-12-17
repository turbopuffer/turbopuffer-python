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

    token: str
    """The token to use when polling the operation."""

    start_time: datetime
    """The time at which the operation started."""

    status: Literal["running"]

    type: str
    """The kind of operation identified by the token."""

    progress: Optional[str] = None
    """A freeform description of the operation's progress.

    May be absent, and its format may change.
    """


class Finished(BaseModel):
    """The copy has finished, successfully or not."""

    token: str
    """The token to use when polling the operation."""

    finish_time: datetime
    """The time at which the operation finished."""

    result: CopyFromNamespaceOperationResult
    """The result of the copy."""

    start_time: datetime
    """The time at which the operation started."""

    status: Literal["finished"]

    type: str
    """The kind of operation identified by the token."""


CopyFromNamespaceOperation: TypeAlias = Annotated[Union[Running, Finished], PropertyInfo(discriminator="status")]
