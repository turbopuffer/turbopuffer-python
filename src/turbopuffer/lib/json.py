from typing import Any, Dict, List, cast

import pydantic

from .._types import Omit, NotGiven
from .._compat import model_dump


def _is_numpy(obj: object) -> bool:
    # Checks the module rather than importing NumPy, which is optional.
    return type(obj).__module__ == "numpy"


def _default(obj: Any) -> Any:
    """Serializes values the JSON library doesn't handle natively.

    NumPy values outside vector attributes (which writes encode as base64
    before this), like an `id` column or an `np.float32` attribute, are
    converted here rather than by walking the body beforehand, so bodies
    without them pay nothing.
    """
    if isinstance(obj, pydantic.BaseModel):
        return model_dump(obj, exclude_unset=True, mode="json")
    if _is_numpy(obj):
        # Arrays meteorjson can't serialize natively (not C-contiguous, or an
        # unsupported dtype like strings) and, without meteorjson, all of them.
        return obj.tolist()
    raise TypeError


def _strip_omitted(obj: object) -> object:
    """Recursively drop dict values that are `Omit` or `NotGiven`.

    Request transforms only strip these at the top level of a body (see
    `_turbopuffer_transform`), so this handles the rare nested one. It only
    runs after serialization fails, so the common case never pays for a walk.
    """
    if isinstance(obj, dict):
        return {
            k: _strip_omitted(v) for k, v in cast(Dict[str, object], obj).items() if not isinstance(v, (Omit, NotGiven))
        }
    if isinstance(obj, (list, tuple)):
        return [_strip_omitted(v) for v in cast(List[object], obj)]
    return obj


try:
    # meteorjson is Trail of Bits' API-compatible fork of orjson, which has
    # unpatched vulnerabilities in its deserialization key cache. It's ~2-12x
    # faster than the stdlib json module for typical turbopuffer payloads.
    import meteorjson

    loads = meteorjson.loads

    def _dumps(obj: Any) -> bytes:
        return meteorjson.dumps(obj, default=_default, option=meteorjson.OPT_SERIALIZE_NUMPY)

except ImportError:
    import json
    from datetime import datetime
    from typing_extensions import override

    loads = json.loads

    def _dumps(obj: Any) -> bytes:
        return json.dumps(obj, cls=_CustomEncoder).encode()

    class _CustomEncoder(json.JSONEncoder):
        @override
        def default(self, o: Any) -> Any:
            if isinstance(o, datetime):
                return o.isoformat()
            if isinstance(o, pydantic.BaseModel) or _is_numpy(o):
                return _default(o)
            return super().default(o)


def dumps(obj: Any) -> bytes:
    try:
        return _dumps(obj)
    except TypeError:
        # Possibly a nested `Omit`/`NotGiven`, so strip them and retry. Anything
        # else that can't be serialized raises the same error again.
        return _dumps(_strip_omitted(obj))
