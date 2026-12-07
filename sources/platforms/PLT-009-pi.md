---
id: PLT-009
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Pi

## Summary
Minimal, extensible agent harness with extensions, skills and prompt templates.

## At a Glance

| | |
|---|---|
| Category | Platforms · Alternative coding agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/badlogic/pi-mono (reviewed at `4d05188`) |
| Documentation | https://github.com/badlogic/pi-mono#readme |
| Related ADRs | ADR-005, ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Alternative platform, reference only | — |
| Claude Code | Not Verified | Alternative platform, reference only | — |
| Codex CLI | Not Verified | Alternative platform, reference only | — |
| Gemini CLI | Not Verified | Alternative platform, reference only | — |
| Grok Build | Not Verified | Alternative platform, reference only | — |

<details>
<summary>Details</summary>

## Key Features
- Extensions, skills, prompt templates

## Limitations
- No built-in subagents or plan mode by design

## Notes
License: MIT.
</details>
