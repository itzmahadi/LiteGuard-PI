# Changelog

All notable project changes are documented here.

This project uses a lightweight versioning scheme. Versions below 1.0.0 may change behavior between releases.

## [0.2.0] - Release candidate

Package metadata and the runtime version are set to `0.2.0`. Linux and Windows CI checks now build both distributions, verify the bundled web UI, install the wheel in a clean environment, and smoke-test the packaged server. The formal GitHub release remains pending final maintainer review and publication.

### Added
- Optional loopback-only local web interface.
- Browser-generated JSON analysis reports that omit the full submitted input.
- Local JSON report import with format validation and no server upload or re-analysis.
- Current-tab in-memory history for recent analyses.
- Expandable rule guide with illustrative examples and links to matching findings.
- HTTP integration tests and browser JavaScript syntax checks in CI.

### Improved
- Package installation exposes `liteguard` and `liteguard-web` console commands.
- Documentation explains local processing, report privacy, heuristic scoring, and evaluation limitations.
- CI verifies tests and both evaluation commands on Python 3.10–3.13.

### Evaluation
- Preserves the initial result on the externally authored, upstream-labelled synthetic test split: 20 TP, 0 FP, 418 TN, and 791 FN (recall 2.47%).
- No detector rules were tuned against that holdout after observing the result.

### Known limitations
- The detector is heuristic and context-blind; it is not a security boundary.
- The external dataset labels have not been independently audited by LiteGuard maintainers.
- The external result demonstrates very low recall on that dataset.
- The web interface is local-only and does not connect to an LLM or enforce downstream tool permissions.
