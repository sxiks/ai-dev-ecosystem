---
id: REF-007
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md, ADR-016]
---

# Hermes Agent

## Summary
Agent with a terminal interface, messaging gateway, scheduled automations and subagents, for any model provider.

## At a Glance

| | |
|---|---|
| Category | References · General agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/NousResearch/hermes-agent (reviewed at `94485992`) |
| Documentation | https://github.com/NousResearch/hermes-agent#readme |
| Related ADRs | ADR-016 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | General agent, reference for the automation flows (T-122) | — |
| Claude Code | Not Verified | General agent, reference for the automation flows (T-122) | — |
| Codex CLI | Not Verified | General agent, reference for the automation flows (T-122) | — |
| Gemini CLI | Not Verified | General agent, reference for the automation flows (T-122) | — |
| Grok Build | Not Verified | General agent, reference for the automation flows (T-122) | — |

<details>
<summary>Details</summary>

## Key Features
- Agent with a terminal interface, messaging gateway, scheduled automations and subagents, for any model provider.

## Limitations
- General agent, not a coding platform

## Notes
License: MIT. Reference for the automation flows (T-122).
</details>
