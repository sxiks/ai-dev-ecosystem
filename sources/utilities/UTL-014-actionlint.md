---
id: UTL-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# actionlint

## Summary
Static checker for GitHub Actions workflow files. Gives diagnostics from the command line on every platform (ADR-015).

## At a Glance

| | |
|---|---|
| Category | Utilities · Command-line check · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/rhysd/actionlint (reviewed at `011a6d1`) |
| Documentation | https://github.com/rhysd/actionlint#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `actionlint` (ADR-015) | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `actionlint` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `actionlint` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `actionlint` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `actionlint` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- `actionlint`

## Limitations
- Last commit 2026-04-19

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT.
</details>
