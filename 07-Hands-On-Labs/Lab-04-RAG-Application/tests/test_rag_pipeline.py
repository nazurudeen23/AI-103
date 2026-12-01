"""Unit tests for Lab 04 Hybrid RAG Pipeline."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rag_pipeline import Chunk, chunk_text, hybrid_search, verify_citations  # noqa: E402


class TestRagPipeline(unittest.TestCase):
    def test_chunk_text_with_overlap(self) -> None:
        text = " ".join(f"w{i}" for i in range(50))
        chunks = chunk_text(text, max_words=30, overlap=10)
        self.assertEqual(len(chunks), 2)

    def test_security_trimming_blocks_unauthorized(self) -> None:
        idx = [
            Chunk("doc-pto-1", "PTO policy carryover 5 days", (0.9, 0.1), ("All-Staff",)),
            Chunk("doc-sal-1", "Executive salary bonus PTO", (0.95, 0.05), ("HR-Admin",)),
        ]
        hits = hybrid_search("PTO", (0.95, 0.05), idx, {"All-Staff"})
        self.assertEqual([h.chunk_id for h in hits], ["doc-pto-1"])

    def test_verify_citations_rejects_fabricated_id(self) -> None:
        hits = [Chunk("doc-pto-1", "PTO policy", (1.0, 0.0), ("All-Staff",))]
        self.assertTrue(verify_citations("Carry over 5 days [doc-pto-1].", hits))
        self.assertFalse(verify_citations("Carry over 10 days [doc-fake].", hits))


if __name__ == "__main__":
    unittest.main()
