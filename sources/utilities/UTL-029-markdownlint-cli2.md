---
id: UTL-029
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# markdownlint-cli2

## Summary
Linter for Markdown files.

## At a Glance

| | |
|---|---|
| Category | Utilities · Documentation check · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/DavidAnson/markdownlint-cli2 (reviewed at `d4df4ce`) |
| Documentation | https://github.com/DavidAnson/markdownlint-cli2#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `markdownlint-cli2 "**/*.md"` | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `markdownlint-cli2 "**/*.md"` | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `markdownlint-cli2 "**/*.md"` | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `markdownlint-cli2 "**/*.md"` | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `markdownlint-cli2 "**/*.md"` | — |

<details>
<summary>Details</summary>

## Key Features
- Configurable rules

## Limitations
- Node.js

## Notes
License: MIT.
</details>
