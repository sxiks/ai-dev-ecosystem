---
id: PLT-013
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# DeepSeek Harness

## Summary
Agent runtime where models, tools, skills, sessions and the agent loop are plugins.

## At a Glance

| | |
|---|---|
| Category | Platforms · Alternative coding agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/deepseek-ai/deepseek-harness (reviewed at `841f76d3`) |
| Documentation | https://github.com/deepseek-ai/deepseek-harness#readme |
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
- Local or hosted models

## Limitations
- Developer preview: the README warns of compatibility-breaking changes

## Notes
License: MIT.
</details>
