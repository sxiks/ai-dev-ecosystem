---
id: REF-006
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md, ADR-016]
---

# OpenClaw

## Summary
Personal assistant that runs on the user's computer and answers in messaging channels; models and agent harnesses are plugins.

## At a Glance

| | |
|---|---|
| Category | References · General agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/openclaw/openclaw (reviewed at `bb92a421e`) |
| Documentation | https://github.com/openclaw/openclaw#readme |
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
- Personal assistant that runs on the user's computer and answers in messaging channels

## Limitations
- Its daily update check is on by default and derives approximate location from the request

## Notes
License: MIT. Reference for the automation flows (T-122).
</details>
