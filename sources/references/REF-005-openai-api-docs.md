---
id: REF-005
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md, ADR-016]
---

# OpenAI API documentation

## Summary
Reference of the OpenAI API (Responses API and tools, Agents SDK, prompt caching, compaction) and of Codex configuration.

## At a Glance

| | |
|---|---|
| Category | References · Documentation · Domain: AI engineering |
| Priority | Low |
| Repository | https://developers.openai.com/api/docs (documentation) |
| Documentation | https://developers.openai.com/api/docs |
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
- Codex pages: configuration, AGENTS.md, MCP, plugins, skills, subagents, hooks

## Limitations
- The API needs a paid key

## Notes
Source of PLT-003; input for the models layer (T-121).
</details>
