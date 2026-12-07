---
id: UTL-026
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# opcode

## Summary
Desktop interface for Claude Code only, with its own usage analytics dashboard.

## At a Glance

| | |
|---|---|
| Category | Utilities · Agentic development environment · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/winfunc/opcode (reviewed at `c24004d`) |
| Documentation | https://github.com/winfunc/opcode#readme |
| Related ADRs | ADR-005 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference only | — |
| Claude Code | Not Verified | Reference only | — |
| Codex CLI | Not Verified | Reference only | — |
| Gemini CLI | Not Verified | Reference only | — |
| Grok Build | Not Verified | Reference only | — |

<details>
<summary>Details</summary>

## Key Features
- Desktop interface for Claude Code only

## Limitations
- Claude Code only; AGPL-3.0

## Notes
Reference.
</details>
