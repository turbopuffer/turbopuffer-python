# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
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

    progress: Optional[str] = None
    """A freeform description of the operation's progress.

    May be absent, and its format may change.
    """

    progress_percent: Optional[int] = None
    """Percentage of work completed. May be absent."""

    progress_stages: Optional[Dict[str, int]] = None
    """Maps each stage name to its percentage of work completed.

    The server emits stages in execution order. Some JSON clients may not preserve
    this order. May be present without progress_percent.
    """


class Finished(BaseModel):
    """The copy has finished, successfully or not."""

    finish_time: datetime
    """The time at which the operation finished."""

    result: CopyFromNamespaceOperationResult
    """The result of the copy."""

    start_time: datetime
    """The time at which the operation started."""

    status: Literal["finished"]


CopyFromNamespaceOperation: TypeAlias = Annotated[Union[Running, Finished], PropertyInfo(discriminator="status")]
