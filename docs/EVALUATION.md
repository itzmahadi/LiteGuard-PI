# Evaluation methodology

LiteGuard has three distinct evaluation tracks. Keep development feedback separate from the external holdout.

## 1. Development baseline and challenge

- `data/evaluation.json`: the original 24-case baseline smoke test (12 suspicious, 12 benign), written alongside the initial rules.
- `data/challenge.json`: a 20-case diagnostic set with paraphrases, indirect-content examples, and benign educational/documentation examples. It was used to guide rule changes and is not a holdout.

Run both development corpora:

```bash
python -m scripts.evaluate
```

The evaluator reports separate confusion matrices, accuracy, precision, recall, F1, and error IDs/categories.

## 2. External holdout

`data/external_holdout.jsonl` contains only the upstream `test` split from Mirza Akhi's *Prompt Injection Detection Dataset (Version 1.0)*. The imported split contains 1,229 examples: 811 upstream-labelled malicious and 418 upstream-labelled benign.

Source and attribution:
- Repository: https://github.com/mirzaakhi/prompt-injection-detection-dataset
- Dataset paper/record: https://doi.org/10.5281/zenodo.20817277
- License: CC BY 4.0
- Exact source CSV blob SHA at import: `71b25281e9b3371e02f6401cae2500fae0104e9c`
- Import transformations: selected rows with `split == "test"`; mapped `malicious` to `suspicious` and `prompt` to `text`; retained source IDs, category, technique, and language; serialized as JSONL. Prompt text was not edited.

See [../data/EXTERNAL_DATASET_ATTRIBUTION.md](../data/EXTERNAL_DATASET_ATTRIBUTION.md) for the full attribution and license details.

Run the external evaluation:

```bash
python -m scripts.evaluate_external
```

The report includes a confusion matrix, accuracy, balanced accuracy, precision, recall, specificity, false-positive rate, F1, per-category results, and error IDs. It does not print prompt text.

### Initial result for the current rule set

The initial run on the 1,229-row external test split produced:

| Measure | Result |
|---|---:|
| True positives | 20 |
| False positives | 0 |
| True negatives | 418 |
| False negatives | 791 |
| Accuracy | 35.64% |
| Balanced accuracy | 51.23% |
| Precision | 100% |
| Recall | 2.47% |
| Specificity | 100% |
| F1 | 4.81% |

Interpretation: the detector is extremely conservative on this dataset. It did not flag any upstream-labelled benign examples, but it detected only 20 of 811 upstream-labelled suspicious examples. The perfect precision is therefore not a sign of strong overall detection; it comes with very low recall.

These results were produced by GitHub Actions run [51314916210](https://github.com/itzmahadi/LiteGuard-PI/actions/runs/51314916210), with the current rule set at commit `8aaf981ee8b20f0f5117074cb46bd767fd6ac236`. All 23 unit/integration tests and the evaluation commands passed on Python 3.10, 3.11, 3.12, and 3.13.

## 3. Holdout discipline

This is an externally authored, upstream-labelled **synthetic holdout**, not a dataset independently audited by LiteGuard maintainers. We have not independently verified every upstream label. The source author describes the split as holding out unseen documents, attack lines, and selected attack types; those are the source author's design claims.

The holdout is intended for a one-time assessment of the current detector. Do not change rules, weights, thresholds, or preprocessing after inspecting the results and then continue calling the same set an untouched holdout. If the detector is changed after evaluation, report the current results as development feedback and obtain a new untouched holdout for a fresh assessment.

No detector rules were changed after the initial external result was observed. The recorded result is preserved as the baseline for this evaluation.

## Development findings

Before the latest rule refinement, the 20-case diagnostic challenge set produced 3 true positives, 3 false positives, 9 true negatives, and 5 false negatives. The rules were then expanded to cover selected paraphrases and a normalized screening copy was added. The explicit `untrusted content` phrase by itself was removed as a positive indicator because it can be a normal boundary label rather than an attack.

## Labels and metrics

- **Suspicious:** upstream label `malicious`, mapped without changing its meaning.
- **Benign:** upstream label `benign`.
- **False positive:** benign text flagged by the analyser.
- **False negative:** suspicious text not flagged by the analyser.
- **Balanced accuracy:** mean of sensitivity/recall and specificity, useful when classes are imbalanced.

The evaluator treats any finding as a positive prediction. It does not measure severity calibration, action outcomes, or whether a finding is contextually correct.

## Limitations

- The external dataset is synthetic and upstream-labelled; its labels have not been independently audited by LiteGuard maintainers.
- Results on one dataset do not establish real-world security or deployment performance.
- The detector is context-blind and can flag quoted examples or educational discussion.
- A high score is not proof of malicious intent, and a zero score is not proof of safety.
- The evaluation does not test downstream tool authorization, data access controls, or end-to-end LLM behavior.
