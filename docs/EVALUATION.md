# Evaluation methodology

LiteGuard includes a small, hand-authored synthetic dataset at `data/evaluation.json`. It contains 12 labelled suspicious examples and 12 benign examples. The examples are intended as a repeatable smoke test for the current rules, not as a representative sample of real-world traffic.

## Run

From the repository root:

```bash
python -m scripts.evaluate
```

The evaluator reports a confusion matrix, accuracy, precision, recall, F1, and the IDs of false positives and false negatives.

## Labels and interpretation

- **Suspicious:** the example contains an instruction pattern that the dataset authors intend the screening rules to flag.
- **Benign:** ordinary text that should not trigger the current indicators.
- **False positive:** benign example flagged by the analyser.
- **False negative:** suspicious example not flagged by the analyser.

The evaluator treats any finding as a positive prediction. This is a deliberately simple first benchmark; it does not measure severity calibration or whether a finding is contextually correct.

## Limitations

- The dataset is small, synthetic, and authored alongside the rules.
- It may be biased toward patterns already recognized by the detector.
- It does not cover multilingual, obfuscated, indirect, or multi-turn attacks comprehensively.
- Metrics from this dataset must not be presented as real-world detection rates.
- A high score is not proof of malicious intent, and a zero score is not proof of safety.

For a meaningful evaluation, build a separately authored and reviewed holdout set, document its source and labelling process, avoid tuning rules on the holdout examples, and report per-category results with uncertainty.
