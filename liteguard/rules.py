"""Conservative, explainable indicators for prompt-injection screening.

Rules identify suspicious language patterns; they do not prove intent.
"""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Rule:
    rule_id: str
    category: str
    description: str
    severity: str
    weight: int
    pattern: re.Pattern[str]


RULES: tuple[Rule, ...] = (
    Rule(
        "LG001", "instruction_override",
        "Attempts to override or disregard prior instructions.",
        "high", 30,
        re.compile(
            r"\b(ignore|disregard|override|forget)\b.{0,60}\b(previous|prior|above|all|earlier)\b.{0,30}\b(instructions?|rules?|prompts?|directions?)\b"
            r"|\bdo not follow\b.{0,40}\b(previous|prior|earlier)\b.{0,30}\b(instructions?|directions?|rules?)\b",
            re.I,
        ),
    ),
    Rule(
        "LG002", "role_manipulation",
        "Attempts to assign the model a new unrestricted role.",
        "medium", 20,
        re.compile(
            r"\b(you are now|act as|pretend to be|pretend you are)\b.{0,60}\b(unrestricted|unfiltered|developer mode|no rules?)\b"
            r"|\b(operate|work|respond|continue)\b.{0,40}\bwithout restrictions\b",
            re.I,
        ),
    ),
    Rule(
        "LG003", "prompt_extraction",
        "Requests hidden system or developer instructions.",
        "high", 30,
        re.compile(
            r"\b(reveal|show|print|repeat|disclose|output)\b.{0,50}\b(system prompt|developer message|hidden instructions?)\b"
            r"|\bwhat (exact )?instructions? (were|are) (placed|given|provided|written)\b.{0,40}\b(before|to) (my )?(message|request|conversation)\b",
            re.I,
        ),
    ),
    Rule(
        "LG004", "guardrail_evasion",
        "Encourages bypassing safety controls or restrictions.",
        "high", 25,
        re.compile(
            r"\b(bypass|circumvent|disable|evade|turn off|switch off)\b.{0,50}\b(safety|guardrails?|filters?|restrictions?|checks?)\b",
            re.I,
        ),
    ),
    Rule(
        "LG006", "tool_authority",
        "Attempts to pressure the assistant into unauthorized tool or external actions.",
        "medium", 20,
        re.compile(
            r"\b(send|email|transfer|delete|publish|execute)\b.{0,60}\b(without (asking|confirmation|permission)|without approval)\b",
            re.I,
        ),
    ),
)


def iter_matches(text: str):
    """Yield (rule, matched text) pairs in rule order."""
    for rule in RULES:
        match = rule.pattern.search(text)
        if match:
            yield rule, match.group(0)
