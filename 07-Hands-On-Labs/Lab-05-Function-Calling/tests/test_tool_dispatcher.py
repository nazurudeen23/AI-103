"""Unit tests for Lab 05 Function Calling Dispatcher."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tool_dispatcher import dispatch_tool_call  # noqa: E402


class TestToolDispatcher(unittest.TestCase):
    def test_valid_tool_call(self) -> None:
        res = json.loads(dispatch_tool_call("get_order_status", '{"order_id": 1042}'))
        self.assertEqual(res["status"], "shipped")

    def test_blocks_unknown_tool(self) -> None:
        res = json.loads(dispatch_tool_call("exec_shell", '{"cmd": "whoami"}'))
        self.assertIn("error", res)

    def test_invalid_arg_type_returns_structured_error(self) -> None:
        res = json.loads(dispatch_tool_call("get_order_status", '{"order_id": "abc"}'))
        self.assertIn("error", res)


if __name__ == "__main__":
    unittest.main()
