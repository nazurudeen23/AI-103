"""Unit tests for Lab 07 Multi-Agent Hybrid Orchestration."""

import asyncio
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from multi_agent_hybrid import deterministic_underwriting_rule, run_orchestration  # noqa: E402


class TestMultiAgentHybrid(unittest.TestCase):
    def test_auto_approved_low_dti(self) -> None:
        res = asyncio.run(run_orchestration(10000.0, 2800.0))
        self.assertEqual(res["decision"], "AUTO_APPROVED")
        self.assertEqual(res["dti_ratio"], 0.28)

    def test_high_dti_requires_human_review(self) -> None:
        res = deterministic_underwriting_rule(5000.0, 3000.0)
        self.assertEqual(res["decision"], "HUMAN_REVIEW_REQUIRED")


if __name__ == "__main__":
    unittest.main()
