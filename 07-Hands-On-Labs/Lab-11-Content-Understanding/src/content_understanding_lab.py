"""Lab 11: Content Understanding Analyzer Schema & Dual RAG/Agent Projection."""

from __future__ import annotations

VALID_METHODS = {"extract", "generate", "classify"}


def validate_analyzer_schema(fields: dict[str, dict[str, object]]) -> None:
    if not fields:
        raise ValueError("Analyzer schema must define at least one field.")
    for name, spec in fields.items():
        method = spec.get("method")
        if method not in VALID_METHODS:
            raise ValueError(f"Field {name!r} has invalid method {method!r}")
        if not str(spec.get("description", "")).strip():
            raise ValueError(f"Field {name!r} requires a non-empty description.")


def project_dual_outputs(raw_result: dict[str, object]) -> tuple[str, dict[str, object]]:
    contents = raw_result["contents"][0]
    markdown = str(contents.get("markdown", ""))
    raw_fields = contents.get("fields", {})
    compact_agent_json = {k: v.get("value") for k, v in raw_fields.items()}
    return markdown, compact_agent_json


if __name__ == "__main__":
    schema = {
        "policy_id": {"type": "string", "method": "extract", "description": "Verbatim policy ID"},
        "claim_type": {"type": "string", "method": "classify", "description": "auto, home, or life"},
        "summary": {"type": "string", "method": "generate", "description": "2-sentence claim summary"},
    }
    validate_analyzer_schema(schema)
    sample = {"contents": [{"markdown": "# Claim\nPolicy P-101", "fields": {"policy_id": {"value": "P-101", "spans": [{"offset": 15}]}}}]}
    md, agent_json = project_dual_outputs(sample)
    print("RAG Markdown:", repr(md))
    print("Agent Compact JSON:", agent_json)
