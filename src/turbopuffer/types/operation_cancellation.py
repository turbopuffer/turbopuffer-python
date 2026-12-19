# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = ["OperationCancellation", "Accepted", "Finished"]


class Accepted(BaseModel):
    """The cancellation request was accepted (HTTP 202)."""

    token: str
    """The original operation token. Use it to poll for the final result."""


class Finished(BaseModel):
    """The operation has already finished (HTTP 200)."""

    status: Literal["OK"]
    """The operation may have succeeded, failed, or been cancelled."""


OperationCancellation: TypeAlias = Union[Accepted, Finished]
