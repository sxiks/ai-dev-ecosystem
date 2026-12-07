---
id: UTL-010
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# ESLint

## Summary
Linter for JavaScript and TypeScript. Gives diagnostics from the command line on every platform (ADR-015).

## At a Glance

| | |
|---|---|
| Category | Utilities · Command-line check · Domain: Frontend; UI/UX design; Mobile |
| Priority | Medium |
| Repository | https://github.com/eslint/eslint (reviewed at `cff5495`) |
| Documentation | https://eslint.org/docs |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `eslint` (ADR-015) | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `eslint` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `eslint` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `eslint` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `eslint` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- `eslint`

## Limitations
- Uses the project's own configuration

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT.
</details>
