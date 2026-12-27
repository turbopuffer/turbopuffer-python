"""Offline tests for base64 vector encoding on writes and decoding of query results."""

import copy
import base64
import struct
from typing import Any, Dict

import pytest

from turbopuffer.lib import json
from turbopuffer.types import NamespaceWriteParams
from turbopuffer.lib.vector import decode_vector, b64decode_vector, b64encode_vector, decode_vector_numpy
from turbopuffer._utils._transform import transform, async_transform

# Known encodings of little-endian f32 vectors.
V_3 = [0.5, -1.25, 3.0]
B64_3 = "AAAAPwAAoL8AAEBA"
B64_ONE = "AACAPw=="
B64_ONE_TWO = "AACAPwAAAEA="


def _transform(body: Dict[str, Any]) -> Any:
    return transform(body, NamespaceWriteParams)


def _wire(body: Dict[str, Any]) -> Any:
    """The body as it's sent: transformed, serialized, and parsed back."""
    return json.loads(json.dumps(_transform(body)))


def test_known_encodings():
    assert b64encode_vector(V_3) == B64_3
    assert b64encode_vector([1.0]) == B64_ONE
    assert b64encode_vector([1.0, 2.0]) == B64_ONE_TWO


def test_upsert_rows_encoded():
    body = {
        "upsert_rows": [{"id": 1, "vector": V_3, "embedding": [1.0], "name": "a"}],
        "schema": {"embedding": {"type": "[1]f32", "ann": True}},
    }
    assert _transform(body) == {
        "upsert_rows": [{"id": 1, "vector": B64_3, "embedding": B64_ONE, "name": "a"}],
        "schema": {"embedding": {"type": "[1]f32", "ann": True}},
    }


def test_upsert_columns_encoded():
    body = {"upsert_columns": {"id": [1, 2], "vector": [[1.0], [1.0, 2.0]], "name": ["a", "b"]}}
    assert _transform(body) == {
        "upsert_columns": {"id": [1, 2], "vector": [B64_ONE, B64_ONE_TWO], "name": ["a", "b"]},
    }


def test_patches_not_encoded():
    # The API rejects vectors in patches, so they're passed through unchanged.
    body = {
        "patch_rows": [{"id": 1, "vector": [1.0]}],
        "patch_columns": {"id": [2], "vector": [[1.0, 2.0]]},
    }
    assert _transform(body) == body


def test_int_vectors_encoded():
    assert _transform({"upsert_rows": [{"id": 1, "vector": [1, 2]}]}) == {
        "upsert_rows": [{"id": 1, "vector": B64_ONE_TWO}]
    }
    # Mixed ints and floats.
    assert _transform({"upsert_columns": {"id": [1], "vector": [[1, 2.0]]}}) == {
        "upsert_columns": {"id": [1], "vector": [B64_ONE_TWO]}
    }


def test_tuple_vectors_encoded():
    assert _transform({"upsert_rows": [{"id": 1, "vector": (1.0, 2.0)}]}) == {
        "upsert_rows": [{"id": 1, "vector": B64_ONE_TWO}]
    }


def test_non_numeric_left_alone():
    # Bools and invalid vectors are passed through for the API to reject.
    body = {"upsert_rows": [{"id": 1, "vector": [True, False]}, {"id": 2, "vector": [1.0, "x"]}]}
    assert _transform(body) == body


def test_strings_none_and_empty_left_alone():
    body: Dict[str, Any] = {
        "upsert_rows": [
            {"id": 1, "vector": B64_3},
            {"id": 2, "vector": None},
            {"id": 3, "vector": []},
        ],
        "upsert_columns": {"id": [1, 2, 3], "vector": [B64_ONE, None, [1.0, 2.0]]},
    }
    assert _transform(body) == {
        "upsert_rows": [
            {"id": 1, "vector": B64_3},
            {"id": 2, "vector": None},
            {"id": 3, "vector": []},
        ],
        "upsert_columns": {"id": [1, 2, 3], "vector": [B64_ONE, None, B64_ONE_TWO]},
    }


def test_idempotent():
    body = {
        "upsert_rows": [{"id": 1, "vector": V_3}],
        "upsert_columns": {"id": [2], "vector": [[1.0], [1.0, 2.0]]},
    }
    once = _transform(body)
    assert _transform(once) == once


def test_caller_objects_not_mutated():
    body: Dict[str, Any] = {
        "upsert_rows": [{"id": 1, "vector": V_3}],
        "upsert_columns": {"id": [2, 3], "vector": [[1.0], (1.0, 2.0)]},
    }
    original = copy.deepcopy(body)
    _transform(body)
    assert body == original


async def test_upserts_encoded_async():
    body = {
        "upsert_rows": [{"id": 1, "vector": [1, 2]}],
        "upsert_columns": {"id": [2], "vector": [[1.0]]},
    }
    assert await async_transform(body, NamespaceWriteParams) == {
        "upsert_rows": [{"id": 1, "vector": B64_ONE_TWO}],
        "upsert_columns": {"id": [2], "vector": [B64_ONE]},
    }


def test_numpy_1d():
    np = pytest.importorskip("numpy")
    for dtype in ("float32", "float64", "float16", "int32"):
        arr = np.array([1, 2], dtype=dtype)
        assert _transform({"upsert_rows": [{"id": 1, "vector": arr}]}) == {
            "upsert_rows": [{"id": 1, "vector": B64_ONE_TWO}]
        }
    assert _transform({"upsert_rows": [{"id": 1, "vector": np.array(V_3)}]}) == {
        "upsert_rows": [{"id": 1, "vector": B64_3}]
    }
    # Big-endian arrays are converted to little-endian.
    assert _transform({"upsert_rows": [{"id": 1, "vector": np.array(V_3, dtype=">f4")}]}) == {
        "upsert_rows": [{"id": 1, "vector": B64_3}]
    }


def test_numpy_2d_columns():
    np = pytest.importorskip("numpy")
    vectors = np.array([[1.0, 2.0], [0.5, 3.0]], dtype=np.float32)
    ids = np.array([1, 2])
    assert _wire({"upsert_columns": {"id": ids, "vector": vectors}}) == {
        "upsert_columns": {"id": [1, 2], "vector": [B64_ONE_TWO, b64encode_vector([0.5, 3.0])]}
    }
    # A list of 1-D arrays works too.
    assert _transform({"upsert_columns": {"id": [1, 2], "vector": list(vectors)}}) == {
        "upsert_columns": {"id": [1, 2], "vector": [B64_ONE_TWO, b64encode_vector([0.5, 3.0])]}
    }


def test_numpy_scalar_lists():
    np = pytest.importorskip("numpy")
    assert _transform({"upsert_rows": [{"id": 1, "vector": [np.float32(1.0), np.float32(2.0)]}]}) == {
        "upsert_rows": [{"id": 1, "vector": B64_ONE_TWO}]
    }
    assert _transform({"upsert_columns": {"id": [1], "vector": [[np.float16(1.0), np.int64(2)]]}}) == {
        "upsert_columns": {"id": [1], "vector": [B64_ONE_TWO]}
    }


def test_numpy_edge_cases():
    np = pytest.importorskip("numpy")
    arr = np.array([1.0, 2.0])
    body = {
        "upsert_rows": [
            {"id": np.int64(1), "vector": np.array([], dtype=np.float32), "tags": np.array(["a", "b"])},
            {"id": 2, "vector": arr, "score": np.float32(0.5), "counts": np.array([1, 2])},
        ],
    }
    assert _wire(body) == {
        "upsert_rows": [
            {"id": 1, "vector": [], "tags": ["a", "b"]},
            {"id": 2, "vector": B64_ONE_TWO, "score": 0.5, "counts": [1, 2]},
        ],
    }
    # The caller's array is unchanged.
    assert arr.dtype == np.float64
    assert arr.tolist() == [1.0, 2.0]


def test_decode_vector_f32():
    assert decode_vector(B64_3) == V_3
    assert decode_vector(B64_ONE, "f32") == [1.0]
    assert decode_vector(b64encode_vector([1.0, 2.0])) == [1.0, 2.0]
    assert b64decode_vector(B64_3) == V_3
    # Already-decoded vectors are passed through as floats.
    assert decode_vector([1, 2.5]) == [1.0, 2.5]


def test_decode_vector_f16():
    encoded = base64.b64encode(struct.pack("<3e", *V_3)).decode()
    assert decode_vector(encoded, "f16") == V_3


def test_decode_vector_i8():
    encoded = base64.b64encode(struct.pack("<4b", -128, -1, 0, 127)).decode()
    decoded = decode_vector(encoded, "i8")
    assert decoded == [-128.0, -1.0, 0.0, 127.0]
    assert all(isinstance(x, float) for x in decoded)


def test_decode_vector_errors():
    with pytest.raises(ValueError):
        decode_vector(B64_3, "f64")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        # 3 bytes isn't a whole number of f32s.
        decode_vector(base64.b64encode(b"abc").decode())
    with pytest.raises(ValueError):
        # Same check in the older helper, which used to leak struct.error.
        b64decode_vector(base64.b64encode(b"abc").decode())


def test_decode_vector_numpy():
    np = pytest.importorskip("numpy")
    arr = decode_vector_numpy(B64_3)
    assert arr.dtype == np.float32
    assert arr.tolist() == V_3

    f16 = decode_vector_numpy(base64.b64encode(struct.pack("<3e", *V_3)).decode(), "f16")
    assert f16.dtype == np.float16
    assert f16.tolist() == V_3

    i8 = decode_vector_numpy(base64.b64encode(struct.pack("<2b", -5, 7)).decode(), "i8")
    assert i8.dtype == np.int8
    assert i8.tolist() == [-5, 7]

    assert decode_vector_numpy([1.0, 2.0]).tolist() == [1.0, 2.0]


def test_numpy_round_trip():
    np = pytest.importorskip("numpy")
    arr = np.array(V_3, dtype=np.float32)
    encoded = _transform({"upsert_rows": [{"id": 1, "vector": arr}]})["upsert_rows"][0]["vector"]
    assert np.array_equal(decode_vector_numpy(encoded), arr)


def test_numpy_outside_vectors_serializes():
    """NumPy values outside vector attributes are converted when serializing,
    not by the transform, including arrays meteorjson can't serialize natively."""
    np = pytest.importorskip("numpy")
    body = {
        "upsert_columns": {
            "id": np.arange(6)[::2],  # Not C-contiguous.
            "vector": np.ones((3, 2), dtype=np.float32),
            "score": np.array([0.5, 1.5, 2.5], dtype=np.float32),
            "tag": np.array(["a", "b", "c"]),
        },
        "upsert_rows": [{"id": np.int64(7), "weight": np.float32(0.25)}],
    }
    assert _wire(body) == {
        "upsert_columns": {
            "id": [0, 2, 4],
            "vector": [b64encode_vector([1.0, 1.0])] * 3,
            "score": [0.5, 1.5, 2.5],
            "tag": ["a", "b", "c"],
        },
        "upsert_rows": [{"id": 7, "weight": 0.25}],
    }
