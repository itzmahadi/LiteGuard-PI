# Local web interface: reports, history, and rule guide

The LiteGuard-PI web interface provides three convenience features around the existing local analysis engine.

## JSON report export

After an analysis, select **Download JSON report**. The report contains:
- Report format version and generation timestamp.
- LiteGuard-PI application name and version.
- The complete analysis response, including risk score, level, finding descriptions, matched indicators, and limitations.

The submitted source text is intentionally excluded. Matched excerpts may still contain portions of the submitted text, so review a report before sharing it.

## Recent analysis history

The page keeps up to ten recent analysis results in JavaScript memory for the current browser tab. Selecting **View** restores a result and makes its JSON report available again. **Clear history** removes the in-memory list. Refreshing or closing the tab clears this history. Nothing is written to localStorage, cookies, or a server-side database.

## Rule guide and interpretation

The page explains the five configured rule IDs (LG001, LG002, LG003, LG004, and LG006). A rule match means only that a configured text pattern was found. It does not establish malicious intent, and absence of a match does not establish safety.

## Privacy and operation

The web server binds to loopback addresses only. Analysis requests are handled by the local Python process. The app does not connect to a hosted model or transmit submitted text. JSON export is generated in the browser on demand. As with any downloaded report, matched excerpts can reveal content that was submitted for analysis.


## Open a previously exported report

Use **Open a previous JSON report** to select a report downloaded from LiteGuard-PI. The browser reads the file locally, validates the report format/version and required analysis fields, and displays the saved findings without sending the file to the Python server or re-running the detector. A valid imported report can be downloaded again.

For safety, imports are limited to 2 MB and malformed or unsupported JSON is rejected. Imported report content is rendered as text; it is not treated as HTML. The report viewer does not restore the original submitted text because exports intentionally omit it.


## Interactive rule guide

Each rule card can be expanded to read its purpose, configured severity/weight, and a short illustrative phrase. **Find in latest results** scrolls to findings for that rule in the currently displayed analysis and highlights them. If the current analysis has no match for that rule, the page reports that instead. The guide describes the current configured patterns; examples are illustrative, not exhaustive detection coverage.

Rule weights contribute to the heuristic score and are not probabilities. The combined score is capped at 100. Severity and risk labels are screening hints only, not proof of malicious intent or safety.
