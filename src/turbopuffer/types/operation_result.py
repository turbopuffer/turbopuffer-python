# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .._models import BaseModel
from .operation_error import OperationError

__all__ = ["OperationResult", "Success", "Error"]


class Success(BaseModel):
    """The operation succeeded."""

    success: object
    """The response body for the operation. Its shape depends on the operation type."""


class Error(BaseModel):
    """The operation failed."""

    error: OperationError
    """The error of an asynchronous operation that failed."""


OperationResult: TypeAlias = Union[Success, Error]
