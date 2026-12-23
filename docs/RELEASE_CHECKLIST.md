# Release readiness checklist

## Current candidate: 0.2.0

- [x] Local web interface and loopback-only server.
- [x] JSON report export and local report import.
- [x] Current-tab analysis history.
- [x] Expandable rule guide and finding highlights.
- [x] Package entry points for `liteguard` and `liteguard-web`.
- [x] Unit and HTTP integration tests.
- [x] Browser JavaScript syntax check in CI.
- [x] Development and external evaluation commands in CI.
- [x] Python 3.10–3.13 CI matrix passes (workflow run 51344774101).
- [x] External holdout result and limitations documented.

## Before creating a public GitHub release

- [x] Confirm the package and runtime versions both report 0.2.0.
- [x] Confirm the MIT license file and package license metadata are present.
- [x] Add CI checks to build wheel and source distribution, verify bundled HTML, and install the wheel in a clean virtual environment.
- [ ] Manually test the documented Windows and Unix launch commands from a clean environment.
- [ ] Review screenshots and documentation for accidental personal data.
- [ ] Create a Git tag and release notes only after the checks above are complete.

## Release policy

Do not describe LiteGuard-PI as production-ready or as a reliable security control. Keep the external holdout result visible. If detector rules are changed after seeing that result, preserve it as a historical baseline and use a new untouched dataset for a fresh evaluation.
