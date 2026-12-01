"""Unit tests for Lab 10 Document Intelligence Pipeline."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from doc_intel_pipeline import split_markdown_by_headings, validate_invoice_extraction  # noqa: E402


class TestDocIntelPipeline(unittest.TestCase):
    def test_split_markdown_preserves_sections(self) -> None:
        md = "# A\ntext\n## B\n| c1 | c2 |\n|---|---|\n| 1 | 2 |"
        chunks = split_markdown_by_headings(md)
        self.assertEqual(len(chunks), 2)
        self.assertIn("| 1 | 2 |", chunks[1])

    def test_low_confidence_or_math_mismatch_routes_to_human(self) -> None:
        self.assertEqual(validate_invoice_extraction([50.0, 50.0], 100.0, 0.70)["status"], "HUMAN_REVIEW")
        self.assertEqual(validate_invoice_extraction([50.0, 40.0], 100.0, 0.95)["status"], "HUMAN_REVIEW")
        self.assertEqual(validate_invoice_extraction([50.0, 50.0], 100.0, 0.95)["status"], "AUTO_POST")


if __name__ == "__main__":
    unittest.main()
