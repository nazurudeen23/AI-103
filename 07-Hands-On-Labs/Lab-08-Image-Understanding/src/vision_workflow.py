"""Lab 08: Multimodal Vision Payload Builder & WCAG Alt-Text Validator."""

from __future__ import annotations


def build_multimodal_message(prompt: str, image_urls: list[str], detail: str = "low") -> dict[str, object]:
    if detail not in {"low", "high", "auto"}:
        raise ValueError(f"Invalid detail level: {detail!r}")
    if not image_urls:
        raise ValueError("At least one image URL is required.")
    content: list[dict[str, object]] = [{"type": "text", "text": prompt}]
    for url in image_urls:
        content.append({"type": "image_url", "image_url": {"url": url, "detail": detail}})
    return {"role": "user", "content": content}


def validate_wcag_alt_text(alt_text: str, max_len: int = 125) -> bool:
    cleaned = alt_text.strip()
    if not cleaned or len(cleaned) > max_len:
        return False
    lowered = cleaned.lower()
    return not (lowered.startswith("image of ") or lowered.startswith("picture of "))


if __name__ == "__main__":
    msg = build_multimodal_message("Compare before and after photos.", ["https://example.com/a.png", "https://example.com/b.png"], detail="high")
    print("Payload parts:", len(msg["content"]))
    print("WCAG valid:", validate_wcag_alt_text("Red warning light illuminated on breaker panel #3."))
