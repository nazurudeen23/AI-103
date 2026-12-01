"""Unit tests for Lab 03 Generative AI Workflow."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from genai_workflow import mock_generator, run_with_reflection, validate_ticket_json  # noqa: E402


class TestGenAIWorkflow(unittest.TestCase):
    def test_valid_ticket_classification(self) -> None:
        res = run_with_reflection("Duplicate invoice charge", mock_generator)
        self.assertEqual(res["category"], "Billing")
        self.assertEqual(res["urgency"], "high")

    def test_reflection_recovers_from_invalid_first_attempt(self) -> None:
        res = run_with_reflection("simulate_bad invoice issue", mock_generator, max_attempts=2)
        self.assertEqual(res["urgency"], "high")

    def test_invalid_urgency_raises(self) -> None:
        with self.assertRaises(ValueError):
            validate_ticket_json('{"category": "IT", "urgency": "critical", "summary": "down"}')


if __name__ == "__main__":
    unittest.main()
