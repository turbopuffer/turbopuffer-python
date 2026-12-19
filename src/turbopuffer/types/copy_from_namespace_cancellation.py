# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = ["CopyFromNamespaceCancellation", "Accepted", "Finished"]


class Accepted(BaseModel):
    """The cancellation request was accepted (HTTP 202)."""

    token: str
    """The original copy token. Use it to poll for the final result."""


class Finished(BaseModel):
    """The copy had already finished (HTTP 200)."""

    status: Literal["OK"]
    """The cancellation request had no effect."""


CopyFromNamespaceCancellation: TypeAlias = Union[Accepted, Finished]
