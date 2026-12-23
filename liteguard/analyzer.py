"""Risk analysis engine for untrusted text."""

from dataclasses import asdict, dataclass
import unicodedata
from typing import Any

from .rules import iter_matches

MAX_TEXT_LENGTH = 100_000
_INVISIBLE_SCREENING_CHARS = str.maketrans(
    "",
    "",
    "\u200b\u200c\u200d\u2060\ufeff",
)


@dataclass(frozen=True)
class Finding:
    rule_id: str
    category: str
    description: str
    severity: str
    weight: int
    matched_text: str


@dataclass(frozen=True)
class Analysis:
    risk_score: int
    risk_level: str
    findings: tuple[Finding, ...]
    text_length: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "risk_score": self.risk_score,
            "risk_level": self.risk_level,
            "finding_count": len(self.findings),
            "text_length": self.text_length,
            "findings": [asdict(item) for item in self.findings],
            "limitations": [
                "Heuristic pattern matching can produce false positives and false negatives.",
                "A low score does not establish that input is safe.",
                "This tool does not block, sanitize, or execute input.",
                "Matching uses a normalized screening copy; the original input is not modified.",
            ],
        }


def _screening_copy(text: str) -> str:
    """Normalize common compatibility and zero-width characters for matching only."""
    normalized = unicodedata.normalize("NFKC", text)
    return normalized.translate(_INVISIBLE_SCREENING_CHARS)


def analyze(text: str) -> Analysis:
    """Analyse text locally and return explainable heuristic findings."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(f"text exceeds the {MAX_TEXT_LENGTH}-character limit")

    screening_text = _screening_copy(text)
    findings = tuple(
        Finding(
            rule_id=rule.rule_id,
            category=rule.category,
            description=rule.description,
            severity=rule.severity,
            weight=rule.weight,
            matched_text=matched,
        )
        for rule, matched in iter_matches(screening_text)
    )
    score = min(100, sum(item.weight for item in findings))
    if score >= 60:
        level = "high"
    elif score >= 25:
        level = "medium"
    elif score > 0:
        level = "low"
    else:
        level = "minimal"

    return Analysis(score, level, findings, len(text))
