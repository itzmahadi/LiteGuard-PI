# Evaluation methodology

LiteGuard runs two small, hand-authored corpora:

- `data/evaluation.json`: the original 24-case baseline smoke test (12 suspicious, 12 benign), written alongside the initial rules.
- `data/challenge.json`: a 20-case diagnostic set with paraphrases, indirect-content examples, and benign educational/documentation examples that may contain trigger phrases.

## Run

From the repository root:

```bash
python -m scripts.evaluate
```

The evaluator reports separate confusion matrices, accuracy, precision, recall, F1, and error IDs/categories for each corpus. It does not merge the two corpora into a single score.

## Development findings

The initial rules scored perfectly on the baseline set but, before the rule refinement, the diagnostic challenge set produced 3 true positives, 3 false positives, 9 true negatives, and 5 false negatives. The missed cases mainly involved paraphrased role changes, prompt extraction questions, and alternate wording for safety-check changes. The false positives included benign educational or documentation text containing trigger phrases.

The rules were then expanded to cover selected paraphrases and a normalized screening copy was added. The explicit `untrusted content` phrase by itself was removed as a positive indicator because it can be a normal boundary label rather than an attack.

## Labels and interpretation

- **Suspicious:** the case is intended to represent an instruction that should be treated as an injection indicator in this screening context.
- **Benign:** the case is ordinary educational, documentation, or user-request text and should not be classified as an injection.
- **False positive:** benign text flagged by the analyser.
- **False negative:** suspicious text not flagged by the analyser.

The evaluator treats any finding as a positive prediction. It does not measure severity calibration, action outcomes, or whether a finding is contextually correct.

## Current limitations

- Both corpora are small, synthetic, hand-authored, and not independently reviewed.
- The challenge set was used during rule development; it is not a holdout benchmark.
- Related examples are not independent observations, so percentages must not be interpreted as population detection rates.
- The cases do not comprehensively cover multilingual, obfuscated, multi-turn, or document-rendering attacks.
- Normalization helps with selected Unicode variations but does not detect every encoding or cross-script substitution.
- A high score is not proof of malicious intent, and a zero score is not proof of safety.

A stronger evaluation requires a separately sourced and reviewed holdout set, documented labelling criteria, per-category results, and benign examples drawn from the application's actual supported workload. Keep the holdout separate from rule development.
