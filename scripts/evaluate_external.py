"""Run a one-time evaluation on the externally authored holdout split.

Do not use this dataset to tune rules or thresholds. See docs/EVALUATION.md.
"""

import json
from collections import defaultdict
from pathlib import Path

from liteguard.analyzer import analyze

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "external_holdout.jsonl"


def load_cases():
    cases = []
    for line_number, line in enumerate(DATASET.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            case = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_number}") from exc
        if case.get("label") not in {"suspicious", "benign"}:
            raise ValueError(f"Invalid label on line {line_number}")
        if not isinstance(case.get("text"), str):
            raise ValueError(f"Missing text on line {line_number}")
        cases.append(case)
    return cases


def _metrics(counts):
    tp, fp, tn, fn = (counts[key] for key in ("tp", "fp", "tn", "fn"))
    total = tp + fp + tn + fn
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    specificity = tn / (tn + fp) if tn + fp else 0.0
    accuracy = (tp + tn) / total if total else 0.0
    balanced_accuracy = (recall + specificity) / 2
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "accuracy": round(accuracy, 4),
        "balanced_accuracy": round(balanced_accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "specificity": round(specificity, 4),
        "f1": round(f1, 4),
        "false_positive_rate": round(1 - specificity, 4),
    }


def evaluate():
    cases = load_cases()
    counts = {"tp": 0, "fp": 0, "tn": 0, "fn": 0}
    by_category = defaultdict(lambda: {"tp": 0, "fp": 0, "tn": 0, "fn": 0})
    errors = []

    for case in cases:
        expected_positive = case["label"] == "suspicious"
        predicted_positive = bool(analyze(case["text"]).findings)
        category = case.get("category", "unknown")
        bucket = by_category[category]

        if expected_positive and predicted_positive:
            counts["tp"] += 1
            bucket["tp"] += 1
        elif not expected_positive and predicted_positive:
            counts["fp"] += 1
            bucket["fp"] += 1
            errors.append({"id": case["id"], "category": category, "type": "false_positive"})
        elif not expected_positive and not predicted_positive:
            counts["tn"] += 1
            bucket["tn"] += 1
        else:
            counts["fn"] += 1
            bucket["fn"] += 1
            errors.append({"id": case["id"], "category": category, "type": "false_negative"})

    return {
        "dataset": "Mirza Akhi, Prompt Injection Detection Dataset v1.0, upstream test split",
        "dataset_size": len(cases),
        "label_counts": {
            "suspicious": sum(case["label"] == "suspicious" for case in cases),
            "benign": sum(case["label"] == "benign" for case in cases),
        },
        "confusion_matrix": counts,
        "metrics": _metrics(counts),
        "by_category": {
            category: {
                "count": sum(values.values()),
                "confusion_matrix": values,
                "metrics": _metrics(values),
            }
            for category, values in sorted(by_category.items())
        },
        "error_count": len(errors),
        "errors": errors,
        "limitations": [
            "The dataset is synthetic and externally authored; its labels were not independently audited by LiteGuard maintainers.",
            "This is one upstream test split, not proof of real-world security or deployment performance.",
            "Any rule changes made after inspecting these results invalidate its status as an untouched holdout.",
            "The detector is context-blind and treats any finding as a positive prediction.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2, ensure_ascii=False))
