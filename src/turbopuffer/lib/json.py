from typing import Any, Dict, List, Tuple, Callable, Iterable, Optional, cast

import pydantic

from .._types import Omit, NotGiven
from .._utils import is_mapping
from .._compat import model_dump

# Iterables converted to lists during one `dumps` call, keyed by
# `id()`. Holding the iterable keeps its id from being reused. The list is
# `None` while the iterable is being consumed, and stays `None` if consuming it
# raised.
_Converted = Dict[int, Tuple[object, Optional[List[object]]]]


def _is_numpy(obj: object) -> bool:
    # Checks the module rather than importing NumPy, which is optional.
    return type(obj).__module__ == "numpy"


def _is_plain_iterable(obj: object) -> bool:
    """Whether `obj` is an iterable to serialize as a JSON array.

    Covers generators, iterators, sets, and other iterables that params typed
    `Iterable[...]` accept but the JSON library can't serialize. Excludes
    strings and mappings, which iterate as characters and keys, and pydantic
    models and NumPy values, which `_default` handles on their own.
    """
    if isinstance(obj, (str, bytes, bytearray, pydantic.BaseModel)) or is_mapping(obj) or _is_numpy(obj):
        return False
    return isinstance(obj, Iterable)


def _iterable_items(obj: object, converted: _Converted) -> List[object]:
    # A generator can appear in multiple fields or be visited again when
    # stripping omitted values. Consume it only once per request body.
    entry = converted.get(id(obj))
    if entry is not None and entry[0] is obj and entry[1] is not None:
        return entry[1]
    converted[id(obj)] = (obj, None)
    items = list(cast(Iterable[object], obj))
    converted[id(obj)] = (obj, items)
    return items


def _default(obj: Any, converted: _Converted) -> Any:
    """Serializes values the JSON library doesn't handle natively.

    NumPy values outside vector attributes (which writes encode as base64
    before this), like an `id` column or an `np.float32` attribute, are
    converted here rather than by walking the body beforehand, so bodies
    without them pay nothing. The same goes for iterables like generators,
    wherever they are in the body.
    """
    if isinstance(obj, pydantic.BaseModel):
        return model_dump(obj, exclude_unset=True, mode="json")
    if _is_numpy(obj):
        # Arrays meteorjson can't serialize natively (not C-contiguous, or an
        # unsupported dtype like strings) and, without meteorjson, all of them.
        return obj.tolist()
    if _is_plain_iterable(obj):
        return _iterable_items(obj, converted)
    raise TypeError(f"Type is not JSON serializable: {type(obj).__name__}")


def _strip_omitted(obj: object, converted: _Converted) -> object:
    """Recursively drop dict values that are `Omit` or `NotGiven`.

    Request transforms only strip these at the top level of a body (see
    `_turbopuffer_transform`), so this handles the rare nested one. It only
    runs after serialization fails, so the common case never pays for a walk.
    Iterables become lists, reusing the ones `_default` already made from
    them, so it doesn't see generators it already consumed as empty.
    """
    if isinstance(obj, dict):
        return {
            k: _strip_omitted(v, converted)
            for k, v in cast(Dict[str, object], obj).items()
            if not isinstance(v, (Omit, NotGiven))
        }
    if isinstance(obj, (list, tuple)):
        return [_strip_omitted(v, converted) for v in cast(List[object], obj)]
    if _is_plain_iterable(obj):
        return [_strip_omitted(v, converted) for v in _iterable_items(obj, converted)]
    return obj


try:
    # meteorjson is Trail of Bits' API-compatible fork of orjson, which has
    # unpatched vulnerabilities in its deserialization key cache. It's ~2-12x
    # faster than the stdlib json module for typical turbopuffer payloads.
    import meteorjson

    loads = meteorjson.loads

    def _dumps(obj: Any, default: Callable[[Any], Any]) -> bytes:
        return meteorjson.dumps(obj, default=default, option=meteorjson.OPT_SERIALIZE_NUMPY)

except ImportError:
    import json
    from datetime import datetime

    loads = json.loads

    def _dumps(obj: Any, default: Callable[[Any], Any]) -> bytes:
        def default_with_datetime(o: Any) -> Any:
            if isinstance(o, datetime):
                return o.isoformat()
            return default(o)

        return json.dumps(obj, default=default_with_datetime).encode()


def dumps(obj: Any) -> bytes:
    converted: _Converted = {}

    def default(o: Any) -> Any:
        return _default(o, converted)

    try:
        return _dumps(obj, default)
    except TypeError:
        # An iterable that raised partway through can't be consumed again, so
        # retrying would send whatever it had left.
        if any(items is None for _, items in converted.values()):
            raise
        # Possibly a nested `Omit`/`NotGiven`, so strip them and retry. Anything
        # else that can't be serialized raises the same error again.
        return _dumps(_strip_omitted(obj, converted), default)
