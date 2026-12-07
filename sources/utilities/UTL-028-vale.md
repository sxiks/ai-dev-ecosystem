---
id: UTL-028
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# Vale

## Summary
Prose linter that checks documentation against style guides; one Go binary.

## At a Glance

| | |
|---|---|
| Category | Utilities · Documentation check · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/errata-ai/vale (reviewed at `659b762`) |
| Documentation | https://vale.sh |
| Related ADRs | ADR-015 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `vale .` | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `vale .` | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `vale .` | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `vale .` | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `vale .` | — |

<details>
<summary>Details</summary>

## Key Features
- Style packages; parallel linting

## Limitations
- Needs a `.vale.ini` and a style package

## Notes
License: MIT. A documentation check in the sense of ADR-015.
</details>
