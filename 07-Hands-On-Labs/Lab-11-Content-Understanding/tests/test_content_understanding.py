"""Unit tests for Lab 11 Content Understanding."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from content_understanding_lab import project_dual_outputs, validate_analyzer_schema  # noqa: E402


class TestContentUnderstanding(unittest.TestCase):
    def test_valid_schema_and_projection(self) -> None:
        schema = {"id": {"type": "string", "method": "extract", "description": "Doc ID"}}
        validate_analyzer_schema(schema)
        md, compact = project_dual_outputs({"contents": [{"markdown": "# Hi", "fields": {"id": {"value": "123", "spans": [1, 2]}}}]})
        self.assertEqual(md, "# Hi")
        self.assertEqual(compact, {"id": "123"})

    def test_invalid_method_raises(self) -> None:
        with self.assertRaises(ValueError):
            validate_analyzer_schema({"id": {"type": "string", "method": "invent", "description": "bad"}})


if __name__ == "__main__":
    unittest.main()
