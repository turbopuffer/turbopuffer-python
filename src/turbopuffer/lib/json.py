from typing import Any

import pydantic

from .._compat import model_dump


def _serialize_pydantic(obj: Any) -> Any:
    if isinstance(obj, pydantic.BaseModel):
        return model_dump(obj, exclude_unset=True, mode="json")
    raise TypeError


try:
    # meteorjson is Trail of Bits' API-compatible fork of orjson, which has
    # unpatched vulnerabilities in its deserialization key cache. It's ~2-12x
    # faster than the stdlib json module for typical turbopuffer payloads.
    import meteorjson

    loads = meteorjson.loads

    def dumps(obj: Any) -> bytes:
        return meteorjson.dumps(obj, default=_serialize_pydantic)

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
            if isinstance(o, pydantic.BaseModel):
                return model_dump(o, exclude_unset=True, mode="json")
            return super().default(o)
