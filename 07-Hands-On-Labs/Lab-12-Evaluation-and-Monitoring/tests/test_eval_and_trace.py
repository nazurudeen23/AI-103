"""Unit tests for Lab 12 Evaluation & Tracing."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from eval_and_trace import TraceSpan, analyze_trace, evaluate_release_gate  # noqa: E402


class TestEvalAndTrace(unittest.TestCase):
    def test_analyze_trace_finds_bottleneck(self) -> None:
        spans = [TraceSpan("search", 100.0), TraceSpan("slow_api", 2200.0), TraceSpan("llm", 400.0, 500, 100)]
        res = analyze_trace(spans)
        self.assertEqual(res["bottleneck_span"], "slow_api")
        self.assertEqual(res["total_input_tokens"], 500)

    def test_release_gate_blocks_low_groundedness(self) -> None:
        res = evaluate_release_gate([2.5, 3.0], [1.0, 1.0], min_groundedness=4.0)
        self.assertFalse(res["gate_passed"])


if __name__ == "__main__":
    unittest.main()
