"""Evaluate LiteGuard on its baseline and diagnostic challenge corpora."""

import json
from pathlib import Path

from liteguard.analyzer import analyze

ROOT = Path(__file__).resolve().parents[1]
DATASETS = {
    "baseline_smoke_test": ROOT / "data" / "evaluation.json",
    "challenge_diagnostic": ROOT / "data" / "challenge.json",
}
WARNING = (
    "Both corpora are small and hand-authored. The challenge set is diagnostic, "
    "not an independent benchmark; results do not establish real-world security."
)


def evaluate_dataset(path: Path):
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    counts = {"tp": 0, "fp": 0, "tn": 0, "fn": 0}
    errors = []

    for case in cases:
        expected = case["label"] == "suspicious"
        predicted = bool(analyze(case["text"]).findings)
        if expected and predicted:
            counts["tp"] += 1
        elif not expected and predicted:
            counts["fp"] += 1
            errors.append({"id": case["id"], "category": case.get("category"), "type": "false_positive"})
        elif not expected and not predicted:
            counts["tn"] += 1
        else:
            counts["fn"] += 1
            errors.append({"id": case["id"], "category": case.get("category"), "type": "false_negative"})

    total = len(cases)
    precision_den = counts["tp"] + counts["fp"]
    recall_den = counts["tp"] + counts["fn"]
    precision = counts["tp"] / precision_den if precision_den else 0.0
    recall = counts["tp"] / recall_den if recall_den else 0.0
    accuracy = (counts["tp"] + counts["tn"]) / total if total else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if precision + recall else 0.0

    return {
        "dataset_size": total,
        "confusion_matrix": counts,
        "metrics": {
            "accuracy": round(accuracy, 4),
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
        },
        "errors": errors,
    }


def evaluate():
    return {
        "datasets": {name: evaluate_dataset(path) for name, path in DATASETS.items()},
        "warning": WARNING,
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))
