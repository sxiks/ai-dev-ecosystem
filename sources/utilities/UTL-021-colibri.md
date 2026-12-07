---
id: UTL-021
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# colibri

## Summary
Experimental C engine that runs large mixture-of-experts models by keeping the active part in RAM and reading experts from disk.

## At a Glance

| | |
|---|---|
| Category | Utilities · Local inference · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/JustVugg/colibri (reviewed at `2a89b1d`) |
| Documentation | https://github.com/JustVugg/colibri#readme |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference: experimental engine, not connected to a platform | — |
| Claude Code | Not Verified | Reference: experimental engine, not connected to a platform | — |
| Codex CLI | Not Verified | Reference: experimental engine, not connected to a platform | — |
| Gemini CLI | Not Verified | Reference: experimental engine, not connected to a platform | — |
| Grok Build | Not Verified | Reference: experimental engine, not connected to a platform | — |

<details>
<summary>Details</summary>

## Key Features
- Large MoE models with 16 GB RAM

## Limitations
- Experimental; 22 GB disk for the smallest model

## Notes
License: Apache-2.0. Reference.
</details>
