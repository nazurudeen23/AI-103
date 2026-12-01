"""Lab 10: Heading-Aware Markdown Chunking & Invoice Confidence Validation."""

from __future__ import annotations

import re


def split_markdown_by_headings(markdown: str) -> list[str]:
    sections = re.split(r"(?m)(?=^#{1,3}\s+)", markdown.strip())
    return [s.strip() for s in sections if s.strip()]


def validate_invoice_extraction(
    line_items: list[float],
    extracted_total: float,
    min_confidence: float,
    threshold: float = 0.85,
) -> dict[str, object]:
    math_ok = abs(sum(line_items) - extracted_total) < 0.01
    conf_ok = min_confidence >= threshold
    status = "AUTO_POST" if (math_ok and conf_ok) else "HUMAN_REVIEW"
    return {"status": status, "math_ok": math_ok, "conf_ok": conf_ok}


if __name__ == "__main__":
    sample_md = "# Summary\nVendor: Contoso\n\n## Items\n| Item | Cost |\n|---|---|\n| GPU | 100.00 |"
    print("Chunks:", len(split_markdown_by_headings(sample_md)))
    print("Validation:", validate_invoice_extraction([60.0, 40.0], 100.0, 0.92))
