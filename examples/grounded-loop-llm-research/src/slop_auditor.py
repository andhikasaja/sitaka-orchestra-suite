"""Deterministic English AI-slop & citation-grounding auditor (Sitaka U1-U24 + EN-1..EN-6)."""

from __future__ import annotations

import math
import re
import statistics
from dataclasses import asdict, dataclass

SLOP_PATTERNS: dict[str, list[re.Pattern[str]]] = {
    "significance_inflation": [
        re.compile(r"\b(?:pivotal|testament|evolving landscape|indelible mark|paradigm shift|game[- ]changer|groundbreaking|transformative|ever[- ]evolving|rapidly evolving)\b", re.I),
    ],
    "ai_prestige_buzzwords": [
        re.compile(r"\b(?:delve|delving|tapestry|interplay|intricate|underscore|underscores|underscoring|foster|fostering|garner|showcase|showcasing|harness|harnessing|realm|multifaceted|holistic|leverage|leveraging|meticulous|nuanced)\b", re.I),
    ],
    "copula_avoidance_and_fillers": [
        re.compile(r"\b(?:serves as|stands as|acts as a catalyst|in order to|due to the fact that|it is important to note that|it is worth noting that|at its core|fundamentally|what really matters|when it comes to|at the end of the day)\b", re.I),
    ],
    "vague_attribution": [
        re.compile(r"\b(?:experts say|researchers agree|observers note|many studies show|widely recognized|it is widely believed|some scholars argue|numerous studies suggest)\b", re.I),
    ],
    "rhetorical_tells": [
        re.compile(r"\bnot only\b[^.]{2,80}\bbut also\b", re.I),
        re.compile(r"\bit(?:'s| is) not just\b[^.]{2,80}\bit(?:'s| is)\b", re.I),
        re.compile(r"\b(?:highlighting|underscoring|reflecting|demonstrating|ensuring)\s+(?:the|a|its|their)\s+\w+", re.I),
        re.compile(r"\bfrom\s+[a-z\s-]{2,30}\s+to\s+[a-z\s-]{2,30}\b", re.I),
    ],
    "chatbot_or_cliche_residue": [
        re.compile(r"\b(?:let's dive in|here's what you need to know|the future looks bright|despite these challenges|continues to thrive|great question|hope this helps|deep dive|unpack|navigate challenges|double down)\b", re.I),
    ],
}

PAREN_CITE_RE = re.compile(
    r"\([A-Z][A-Za-z\-]+(?:\s+(?:&|and)\s+[A-Z][A-Za-z\-]+|\s+et\s+al\.)?,\s*\d{4}[a-z]?(?:;\s*[A-Z][^)]*\d{4})*\)"
)
NARRATIVE_CITE_RE = re.compile(
    r"\b[A-Z][A-Za-z\-]+(?:\s+(?:&|and)\s+[A-Z][A-Za-z\-]+|\s+et\s+al\.)\s*\(\d{4}[a-z]?\)"
)
VAGUE_CLAIM_RE = re.compile(r"\b(?:experts say|researchers agree|many studies show|observers note|widely recognized|numerous studies|studies suggest|some scholars argue|it is widely believed)\b", re.I)
WORD_RE = re.compile(r"\b[A-Za-z0-9][A-Za-z0-9'-]*\b")


@dataclass
class AuditMetrics:
    word_count: int
    sentence_count: int
    slop_total: int
    slop_per_1k: float
    category_counts: dict[str, int]
    mean_sent_len: float
    sent_len_cv: float
    lexical_diversity_rttr: float
    verified_citations: int
    vague_attributions: int
    verified_citation_ratio: float


def strip_markdown_noise(text: str) -> str:
    """Remove code fences, tables, headings, and reference lists for prose analysis."""
    cleaned_lines = []
    in_code = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if s.startswith("#") or s.startswith("|") or s.startswith("<details>") or s.startswith("</details>"):
            continue
        if s.lower() in {"references", "## references", "### references"}:
            break
        cleaned_lines.append(line)
    out = "\n".join(cleaned_lines)
    out = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", out)
    out = re.sub(r"[*_`]", "", out)
    return out


def audit_prose(text: str, strip_md: bool = False) -> AuditMetrics:
    """Compute deterministic English anti-slop, cadence, lexical richness, and grounding metrics."""
    prose = strip_markdown_noise(text) if strip_md else text
    words = WORD_RE.findall(prose)
    n_words = max(len(words), 1)
    lower_words = [w.lower() for w in words]
    unique_words = len(set(lower_words))
    rttr = unique_words / math.sqrt(n_words)

    raw_sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", prose.strip()) if len(WORD_RE.findall(s)) >= 3]
    sent_lens = [len(WORD_RE.findall(s)) for s in raw_sents] or [n_words]
    mean_len = statistics.mean(sent_lens)
    std_len = statistics.pstdev(sent_lens) if len(sent_lens) > 1 else 0.0
    cv = std_len / mean_len if mean_len > 0 else 0.0

    cat_counts: dict[str, int] = {}
    total_slop = 0
    for cat, pats in SLOP_PATTERNS.items():
        cnt = sum(len(p.findall(prose)) for p in pats)
        cat_counts[cat] = cnt
        total_slop += cnt

    slop_per_1k = (total_slop / n_words) * 1000.0
    verified_cites = len(PAREN_CITE_RE.findall(prose)) + len(NARRATIVE_CITE_RE.findall(prose))
    vague_cites = len(VAGUE_CLAIM_RE.findall(prose))
    denom = verified_cites + vague_cites
    grounding_ratio = (verified_cites / denom) if denom > 0 else 0.0

    return AuditMetrics(
        word_count=n_words,
        sentence_count=len(sent_lens),
        slop_total=total_slop,
        slop_per_1k=round(slop_per_1k, 2),
        category_counts=cat_counts,
        mean_sent_len=round(mean_len, 2),
        sent_len_cv=round(cv, 3),
        lexical_diversity_rttr=round(rttr, 3),
        verified_citations=verified_cites,
        vague_attributions=vague_cites,
        verified_citation_ratio=round(grounding_ratio, 3),
    )


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path

    if len(sys.argv) < 2:
        raise SystemExit("Usage: python slop_auditor.py <markdown_or_text_file>")
    p = Path(sys.argv[1])
    res = audit_prose(p.read_text(encoding="utf-8"), strip_md=p.suffix.lower() == ".md")
    print(json.dumps(asdict(res), indent=2))
