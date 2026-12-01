"""Lab 04: Local Hybrid RAG Pipeline with Security Trimming & Citation Verification."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    text: str
    vector: tuple[float, ...]
    allowed_groups: tuple[str, ...]


def chunk_text(text: str, max_words: int = 40, overlap: int = 10) -> list[str]:
    words = text.split()
    if max_words <= overlap:
        raise ValueError("max_words must be greater than overlap")
    chunks: list[str] = []
    step = max_words - overlap
    for i in range(0, len(words), step):
        part = " ".join(words[i : i + max_words])
        if part:
            chunks.append(part)
        if i + max_words >= len(words):
            break
    return chunks


def _cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def hybrid_search(
    query: str,
    query_vec: tuple[float, ...],
    index: list[Chunk],
    user_groups: set[str],
    top_k: int = 2,
) -> list[Chunk]:
    q_terms = set(re.findall(r"\w+", query.lower()))
    scored: list[tuple[float, Chunk]] = []
    for ch in index:
        if not (set(ch.allowed_groups) & user_groups):
            continue
        c_terms = set(re.findall(r"\w+", ch.text.lower()))
        kw_score = len(q_terms & c_terms) / max(len(q_terms), 1)
        vec_score = _cosine(query_vec, ch.vector)
        scored.append((0.5 * kw_score + 0.5 * vec_score, ch))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored[:top_k]]


def verify_citations(answer: str, retrieved: list[Chunk]) -> bool:
    cited = set(re.findall(r"\[([a-zA-Z0-9_-]+)\]", answer))
    valid = {c.chunk_id for c in retrieved}
    return cited.issubset(valid)


if __name__ == "__main__":
    idx = [
        Chunk("doc-pto-1", "Employees may carry over up to 5 PTO days per year.", (0.9, 0.1), ("All-Staff",)),
        Chunk("doc-sal-1", "Executive bonus pool is 15% of EBITDA.", (0.8, 0.2), ("HR-Admin",)),
    ]
    hits = hybrid_search("PTO carryover days", (0.9, 0.1), idx, {"All-Staff"})
    ans = f"You can carry over up to 5 PTO days [{hits[0].chunk_id}]."
    print("Retrieved:", [h.chunk_id for h in hits])
    print("Answer:", ans, "| Citations valid:", verify_citations(ans, hits))
