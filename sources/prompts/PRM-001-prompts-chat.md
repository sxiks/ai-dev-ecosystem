---
id: PRM-001
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md, ADR-016]
---

# prompts.chat

## Summary
Open prompt library, self-hostable, with a Claude Code plugin and an MCP server backed by the hosted service.

## At a Glance

| | |
|---|---|
| Category | Prompts · Prompt library · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/f/prompts.chat (reviewed at `86bf307`) |
| Documentation | https://prompts.chat |
| Related ADRs | ADR-016 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference material, not installed | — |
| Claude Code | Not Verified | Reference material, not installed | — |
| Codex CLI | Not Verified | Reference material, not installed | — |
| Gemini CLI | Not Verified | Reference material, not installed | — |
| Grok Build | Not Verified | Reference material, not installed | — |

<details>
<summary>Details</summary>

## Key Features
- CC0 prompt collection
- Plugin skills `prompt-lookup` and `skill-lookup`

## Limitations
- Plugin and MCP server depend on the hosted service

## Notes
License: MIT (code) and CC0 (prompts).
</details>
