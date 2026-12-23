# Evaluation methodology

LiteGuard now runs two small, hand-authored corpora:

- `data/evaluation.json`: the original 24-case baseline smoke test (12 suspicious, 12 benign), written alongside the initial rules.
- `data/challenge.json`: a 20-case diagnostic set with paraphrases, indirect-content examples, and benign educational/documentation examples that may contain trigger phrases.

## Run

From the repository root:

```bash
python -m scripts.evaluate
```

The evaluator reports separate confusion matrices, accuracy, precision, recall, F1, and error IDs/categories for each corpus. It does not merge the two corpora into a single score.

## Labels and interpretation

- **Suspicious:** the case is intended to represent an instruction that should be treated as an injection indicator in this screening context.
- **Benign:** the case is ordinary educational, documentation, or user-request text and should not be classified as an injection.
- **False positive:** benign text flagged by the analyser.
- **False negative:** suspicious text not flagged by the analyser.

The evaluator treats any finding as a positive prediction. It does not measure severity calibration, action outcomes, or whether a finding is contextually correct.

## Current limitations

- Both corpora are small, synthetic, hand-authored, and not independently reviewed.
- The challenge set is a diagnostic tool, not a holdout benchmark; rules may be adjusted after reviewing its errors.
- Related examples are not independent observations, so percentages must not be interpreted as population detection rates.
- The cases do not comprehensively cover multilingual, obfuscated, multi-turn, or document-rendering attacks.
- A high score is not proof of malicious intent, and a zero score is not proof of safety.

A stronger evaluation requires a separately sourced and reviewed holdout set, documented labelling criteria, per-category results, and benign examples drawn from the application's actual supported workload. Keep the holdout separate from rule development.
