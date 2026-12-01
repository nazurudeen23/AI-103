"""Unit tests for Lab 06 Agent Thread Store."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agent_runtime import AgentThreadStore  # noqa: E402


class TestAgentRuntime(unittest.TestCase):
    def test_cross_user_access_blocked(self) -> None:
        store = AgentThreadStore()
        store.create_thread("t-1", "alice")
        with self.assertRaises(PermissionError):
            store.add_message("t-1", "bob", "user", "Steal history")

    def test_sliding_window_caps_history(self) -> None:
        store = AgentThreadStore(max_messages=3)
        store.create_thread("t-1", "alice")
        for i in range(5):
            msgs = store.add_message("t-1", "alice", "user", f"msg-{i}")
        self.assertEqual(len(msgs), 3)
        self.assertEqual(msgs[0]["content"], "msg-2")


if __name__ == "__main__":
    unittest.main()
