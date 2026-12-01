"""Lab 03: Generative AI Workflow with Structured JSON & Bounded Reflection."""

from __future__ import annotations

import argparse
import json
from typing import Callable

ALLOWED_URGENCY = {"low", "medium", "high"}


def validate_ticket_json(raw: str) -> dict[str, str]:
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Output must be a JSON object.")
    for key in ("category", "urgency", "summary"):
        if key not in data or not str(data[key]).strip():
            raise ValueError(f"Missing required field: {key}")
    if data["urgency"] not in ALLOWED_URGENCY:
        raise ValueError(f"Invalid urgency: {data['urgency']!r}")
    return {k: str(data[k]).strip() for k in ("category", "urgency", "summary")}


def run_with_reflection(
    ticket_text: str,
    generate_fn: Callable[[str, str], str],
    max_attempts: int = 2,
) -> dict[str, str]:
    feedback = ""
    last_err: Exception | None = None
    for _ in range(max_attempts):
        raw = generate_fn(ticket_text, feedback)
        try:
            return validate_ticket_json(raw)
        except (json.JSONDecodeError, ValueError) as exc:
            last_err = exc
            feedback = f"Fix validation error: {exc}"
    raise ValueError(f"Failed after {max_attempts} attempts: {last_err}")


def mock_generator(ticket_text: str, feedback: str) -> str:
    if not feedback and "simulate_bad" in ticket_text:
        return '{"category": "Billing", "urgency": "urgent"}'
    return json.dumps(
        {
            "category": "Billing" if "invoice" in ticket_text.lower() else "General",
            "urgency": "high",
            "summary": ticket_text[:60],
        }
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["local"], default="local")
    args = parser.parse_args()
    print(run_with_reflection("Duplicate invoice charge on account", mock_generator))
