"""Unit tests for Lab 08 Vision Workflow."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vision_workflow import build_multimodal_message, validate_wcag_alt_text  # noqa: E402


class TestVisionWorkflow(unittest.TestCase):
    def test_multi_image_payload(self) -> None:
        msg = build_multimodal_message("Inspect", ["https://a/1.png", "https://a/2.png"], detail="high")
        self.assertEqual(len(msg["content"]), 3)

    def test_wcag_rejects_redundant_prefix_and_long_text(self) -> None:
        self.assertFalse(validate_wcag_alt_text("Image of a red car"))
        self.assertFalse(validate_wcag_alt_text("x" * 130))
        self.assertTrue(validate_wcag_alt_text("Bar chart showing Q4 revenue up 18% year-over-year."))


if __name__ == "__main__":
    unittest.main()
