from typing import Any

import pydantic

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


try:
    # meteorjson is Trail of Bits' API-compatible fork of orjson, which has
    # unpatched vulnerabilities in its deserialization key cache. It's ~2-12x
    # faster than the stdlib json module for typical turbopuffer payloads.
    import meteorjson

    loads = meteorjson.loads

    def dumps(obj: Any) -> bytes:
        return meteorjson.dumps(obj, default=_default, option=meteorjson.OPT_SERIALIZE_NUMPY)

except ImportError:
    import json
    from datetime import datetime
    from typing_extensions import override

    loads = json.loads

    def dumps(obj: Any) -> bytes:
        return json.dumps(obj, cls=_CustomEncoder).encode()

    class _CustomEncoder(json.JSONEncoder):
        @override
        def default(self, o: Any) -> Any:
            if isinstance(o, datetime):
                return o.isoformat()
            if isinstance(o, pydantic.BaseModel) or _is_numpy(o):
                return _default(o)
            return super().default(o)
