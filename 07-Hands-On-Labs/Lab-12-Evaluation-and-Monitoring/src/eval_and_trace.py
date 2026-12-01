"""Lab 12: Evaluation Gate & Distributed Trace Latency/Token Breakdown."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TraceSpan:
    name: str
    duration_ms: float
    input_tokens: int = 0
    output_tokens: int = 0


def analyze_trace(spans: list[TraceSpan]) -> dict[str, object]:
    if not spans:
        raise ValueError("Trace must contain at least one span.")
    total_ms = sum(s.duration_ms for s in spans)
    bottleneck = max(spans, key=lambda s: s.duration_ms)
    return {
        "total_ms": round(total_ms, 2),
        "bottleneck_span": bottleneck.name,
        "total_input_tokens": sum(s.input_tokens for s in spans),
        "total_output_tokens": sum(s.output_tokens for s in spans),
    }


def evaluate_release_gate(
    groundedness_scores: list[float],
    tool_accuracy_scores: list[float],
    min_groundedness: float = 4.0,
    min_tool_accuracy: float = 0.9,
) -> dict[str, object]:
    avg_g = sum(groundedness_scores) / len(groundedness_scores)
    avg_t = sum(tool_accuracy_scores) / len(tool_accuracy_scores)
    passed = avg_g >= min_groundedness and avg_t >= min_tool_accuracy
    return {
        "gate_passed": passed,
        "avg_groundedness": round(avg_g, 3),
        "avg_tool_accuracy": round(avg_t, 3),
    }


if __name__ == "__main__":
    spans = [
        TraceSpan("ai_search", 120.0),
        TraceSpan("llm_plan", 650.0, input_tokens=900, output_tokens=120),
        TraceSpan("crm_api_tool", 2400.0),
        TraceSpan("llm_synth", 580.0, input_tokens=1400, output_tokens=220),
    ]
    print("Trace:", analyze_trace(spans))
    print("Eval gate:", evaluate_release_gate([4.5, 4.2, 4.8], [1.0, 1.0, 1.0]))
