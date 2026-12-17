import struct
from typing import TYPE_CHECKING, Any, List, Tuple, Union, Sequence, cast
from typing_extensions import Literal

import pybase64

from turbopuffer._utils._utils import lru_cache

if TYPE_CHECKING:
    import numpy as np

__all__ = [
    "VectorDtype",
    "b64encode_vector",
    "b64decode_vector",
    "decode_vector",
    "decode_vector_numpy",
]

VectorDtype = Literal["f32", "f16", "i8"]
"""The element type of a vector, as given by its attribute's type in the namespace schema.

`f32` for `[N]f32` vectors (the default), `f16` for `[N]f16`, and `i8` for `[N]i8`.
"""

# dtype -> (struct format character, bytes per element, numpy dtype)
_DTYPES = {
    "f32": ("f", 4, "<f4"),
    "f16": ("e", 2, "<f2"),
    "i8": ("b", 1, "i1"),
}


@lru_cache(maxsize=64)
def _get_struct(vector_length: int) -> struct.Struct:
    return struct.Struct(f"<{vector_length}f")


@lru_cache(maxsize=64)
def _get_dtype_struct(format_char: str, vector_length: int) -> struct.Struct:
    return struct.Struct(f"<{vector_length}{format_char}")


def _dtype_info(dtype: str) -> Tuple[str, int, str]:
    info = _DTYPES.get(dtype)
    if info is None:
        raise ValueError(f"unsupported vector dtype {dtype!r}; expected one of {', '.join(_DTYPES)}")
    return info


def b64encode_vector(vector: Sequence[float]) -> str:
    """
    Encodes a list of floats into a base64 string representation of the float
    array in a little-endian binary format.

    Args:
        vector (List[float]): The list of floats to encode.

    Returns:
        str: The base64 encoded string representation of the vector.
    """
    packed = _get_struct(len(vector)).pack(*vector)
    return pybase64.b64encode_as_string(packed)


def b64decode_vector(encoded: str) -> List[float]:
    """
    Decodes a base64 string representation of a float array in a little-endian
    binary format into a list of floats.

    Args:
        encoded (str): The base64 encoded string representation of the vector.

    Returns:
        List[float]: The decoded list of floats.
    """
    packed = pybase64.b64decode(encoded, validate=True)
    return list(_get_struct(len(packed) // 4).unpack(packed))


def _b64decode_bytes(encoded: str, item_size: int) -> bytes:
    packed = pybase64.b64decode(encoded, validate=True)
    if len(packed) % item_size != 0:
        raise ValueError(f"decoded vector is {len(packed)} bytes, which isn't a multiple of {item_size}")
    return packed


def decode_vector(value: Union[str, Sequence[float]], dtype: VectorDtype = "f32") -> List[float]:
    """Decodes a vector returned by a query into a list of floats.

    Queries made with `vector_encoding="base64"` return each vector as a base64
    string of its little-endian bytes, in the vector's own element type. Pass the
    type from the namespace schema as `dtype`: `"f32"` (the default) for
    `[N]f32` vectors, `"f16"` for `[N]f16`, and `"i8"` for `[N]i8`.

    Vectors that are already decoded (lists, as returned without
    `vector_encoding="base64"`) are returned as a list of floats, so this can be
    used regardless of the encoding requested.

    Args:
        value: A base64 string, or an already-decoded list of numbers.
        dtype: The vector's element type.

    Returns:
        List[float]: The decoded vector.
    """
    format_char, item_size, _ = _dtype_info(dtype)
    if not isinstance(value, str):
        return [float(x) for x in value]
    packed = _b64decode_bytes(value, item_size)
    values = _get_dtype_struct(format_char, len(packed) // item_size).unpack(packed)
    if format_char == "b":
        return [float(x) for x in values]
    return list(values)


def decode_vector_numpy(value: Union[str, Sequence[float]], dtype: VectorDtype = "f32") -> "np.ndarray[Any, Any]":
    """Like `decode_vector`, but returns a 1-D NumPy array instead of a list.

    The array's dtype matches the vector's: `float32` for `"f32"`, `float16` for
    `"f16"`, and `int8` for `"i8"`. Arrays decoded from base64 are read-only views
    over the decoded bytes; call `.copy()` for a writable one. Requires NumPy.
    """
    import numpy as np

    _, item_size, np_dtype = _dtype_info(dtype)
    if not isinstance(value, str):
        return np.asarray(value, dtype=np_dtype)
    return np.frombuffer(_b64decode_bytes(value, item_size), dtype=np_dtype)


def is_numpy(value: object) -> bool:
    """Whether `value` is a NumPy array or scalar, without importing NumPy."""
    return type(value).__module__ == "numpy"


def b64encode_ndarray(arr: Any) -> Any:
    """Encodes a NumPy array for a write: a 1-D array becomes a base64 string, and
    an array with more dimensions a list of encoded sub-arrays (e.g. a 2-D array
    of vectors in a column write becomes a list of base64 strings).

    Arrays that can't be vectors are converted to plain Python values so they
    can still be serialized.
    """
    ndim = cast(int, arr.ndim)
    if ndim == 0:
        return arr.item()
    if ndim > 1:
        return [b64encode_ndarray(sub) for sub in arr]
    if arr.size == 0 or arr.dtype.kind not in "fiu":
        return arr.tolist()
    return pybase64.b64encode_as_string(arr.astype("<f4", copy=False).tobytes())
