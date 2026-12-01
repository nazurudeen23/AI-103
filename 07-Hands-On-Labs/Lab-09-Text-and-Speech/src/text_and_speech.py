"""Lab 09: PII Redaction, Tone Routing, & Safe SSML Generation."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")


def redact_pii(text: str) -> str:
    masked = EMAIL_RE.sub("[REDACTED_EMAIL]", text)
    return SSN_RE.sub("[REDACTED_SSN]", masked)


def build_ssml(text: str, voice: str = "en-US-JennyNeural", rate: str = "0%") -> str:
    safe_text = escape(text)
    ssml = (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">'
        f'<voice name="{escape(voice)}"><prosody rate="{escape(rate)}">{safe_text}</prosody></voice>'
        f"</speak>"
    )
    ET.fromstring(ssml)  # Validate well-formed XML
    return ssml


if __name__ == "__main__":
    raw = "My email is alice@contoso.com and SSN is 123-45-6789."
    print("Redacted:", redact_pii(raw))
    print("SSML:", build_ssml("Terms & conditions apply for AI-103."))
