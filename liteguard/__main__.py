"""Command-line entry point: python -m liteguard."""

import argparse
import json
import sys
from pathlib import Path

from .analyzer import MAX_TEXT_LENGTH, analyze


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="liteguard",
        description="Explainable heuristic screening for prompt-injection indicators.",
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("text", nargs="?", help="Text to analyse.")
    source.add_argument("--file", type=Path, help="Read text from a UTF-8 file.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        text = args.file.read_text(encoding="utf-8") if args.file else args.text
        if len(text) > MAX_TEXT_LENGTH:
            raise ValueError(f"input exceeds the {MAX_TEXT_LENGTH}-character limit")
        result = analyze(text)
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        print(f"liteguard: error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print(f"Risk: {result.risk_level.upper()} ({result.risk_score}/100)")
        print(f"Findings: {len(result.findings)}")
        for item in result.findings:
            print(f"- [{item.rule_id}] {item.category} ({item.severity}): {item.description}")
            print(f"  Indicator: {item.matched_text!r}")
        if not result.findings:
            print("No configured indicators matched.")
        print("\nNote: heuristic screening only; a clean result is not proof of safety.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
