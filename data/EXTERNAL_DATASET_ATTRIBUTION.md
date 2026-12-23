# External holdout dataset attribution

LiteGuard-PI includes the **test split only** from the externally authored *Prompt Injection Detection Dataset (Version 1.0)* by Mirza Akhi.

- Original repository: https://github.com/mirzaakhi/prompt-injection-detection-dataset
- Original data file: https://github.com/mirzaakhi/prompt-injection-detection-dataset/blob/main/prompt_injection_dataset.csv
- Source file blob SHA at import: `71b25281e9b3371e02f6401cae2500fae0104e9c`
- Citation: Mirza Akhi. (2026). *Prompt Injection Detection Dataset (Version 1.0).* https://doi.org/10.5281/zenodo.20817277
- Dataset license: Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Changes made: selected rows where the upstream `split` field is `test`; mapped `malicious` to `suspicious` and `prompt` to `text`; retained the source IDs, labels' categories, techniques and language fields; serialized as JSON Lines. Prompt text itself is unchanged.

The imported test split contains 1,229 examples: 811 upstream-labelled malicious and 418 upstream-labelled benign. It includes the upstream author's held-out categories and language samples.

## Important interpretation

This is an **externally authored, upstream-labelled synthetic holdout**, not a dataset independently audited by LiteGuard maintainers. We have not independently verified every upstream label. The source author describes the split as holding out unseen documents, attack lines, and selected attack types. These are the source author's dataset-design claims, not a guarantee of generalization to real deployments.

The holdout is for one-time evaluation of the current LiteGuard rule set. Do not tune rules, thresholds, or preprocessing against these results and continue calling this split a holdout. If the detector is changed after results are inspected, report the current score as development feedback and obtain a new untouched holdout for a fresh evaluation.

See `docs/EVALUATION.md` for methodology.
