"""Unit tests for Lab 09 Text & Speech Helpers."""

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from text_and_speech import build_ssml, redact_pii  # noqa: E402


class TestTextAndSpeech(unittest.TestCase):
    def test_redact_pii_masks_email_and_ssn(self) -> None:
        out = redact_pii("Contact bob@contoso.com or 123-45-6789")
        self.assertNotIn("bob@contoso.com", out)
        self.assertNotIn("123-45-6789", out)
        self.assertIn("[REDACTED_EMAIL]", out)
        self.assertIn("[REDACTED_SSN]", out)

    def test_build_ssml_escapes_xml(self) -> None:
        ssml = build_ssml("R&D <test> 100%")
        root = ET.fromstring(ssml)
        self.assertTrue(root.tag.endswith("speak"))


if __name__ == "__main__":
    unittest.main()
