# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["OperationError", "Detail"]


class Detail(BaseModel):
    """The response to an unsuccessful request."""

    error: str
    """The error message."""

    status: Literal["error"]
    """The status of the request."""

    help_url: Optional[str] = None
    """A link to the docs page that explains the error. Only present on some errors."""


class OperationError(BaseModel):
    """The error of an asynchronous operation that failed."""

    detail: Detail
    """The response to an unsuccessful request."""

    status_code: int
    """The HTTP status code of the operation's error."""
