"""Lab 05: Safe Function-Calling Tool Dispatcher."""

from __future__ import annotations

import json
from typing import Any, Callable


def get_order_status(order_id: int) -> dict[str, Any]:
    if not isinstance(order_id, int) or order_id <= 0:
        raise ValueError("order_id must be a positive integer.")
    orders = {1042: "shipped", 1043: "processing"}
    return {"order_id": order_id, "status": orders.get(order_id, "not_found")}


TOOL_REGISTRY: dict[str, Callable[..., dict[str, Any]]] = {
    "get_order_status": get_order_status,
}


def dispatch_tool_call(name: str, arguments_json: str) -> str:
    if name not in TOOL_REGISTRY:
        return json.dumps({"error": f"Tool {name!r} is not allowlisted."})
    try:
        args = json.loads(arguments_json)
        if not isinstance(args, dict):
            return json.dumps({"error": "Arguments must be a JSON object."})
        result = TOOL_REGISTRY[name](**args)
        return json.dumps(result)
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        return json.dumps({"error": str(exc)})


if __name__ == "__main__":
    print(dispatch_tool_call("get_order_status", '{"order_id": 1042}'))
    print(dispatch_tool_call("drop_table", "{}"))
