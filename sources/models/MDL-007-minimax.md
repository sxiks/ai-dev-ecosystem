---
id: MDL-007
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# MiniMax models

## Summary
Open-weight coding and agent models from MiniMax; too large for a test machine, usable through an API.

## At a Glance

| | |
|---|---|
| Category | Models · Open-weight (hosted use) · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://www.minimax.io |
| Documentation | https://www.minimax.io |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference: not run locally; API use not researched | — |
| Claude Code | Not Verified | Reference: not run locally; API use not researched | — |
| Codex CLI | Not Verified | Reference: not run locally; API use not researched | — |
| Gemini CLI | Not Verified | Reference: not run locally; API use not researched | — |
| Grok Build | Not Verified | Reference: not run locally; API use not researched | — |

<details>
<summary>Details</summary>

## Key Features
- Coding and agent models

## Limitations
- Licenses differ by version: M2 and M2.5 under MIT; M2.7 needs written authorization for commercial use (intake 2026-12-01)

## Notes
Reference.
</details>
