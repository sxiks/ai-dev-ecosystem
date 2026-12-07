---
id: SKL-055
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md, ADR-010]
---

# OpenAI Docs skill

## Summary
OpenAI's skill that makes the agent use the OpenAI Docs MCP first for OpenAI and Codex questions, then official OpenAI domains.

## At a Glance

| | |
|---|---|
| Category | Skills · Documentation · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/openai/skills — `skills/.curated/openai-docs` (reviewed at `49f948f`) |
| Documentation | https://developers.openai.com/learn/docs-mcp |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Pairs with MCP-027 |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Pairs with MCP-027 |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Pairs with MCP-027 |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Pairs with MCP-027 |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Pairs with MCP-027 |

<details>
<summary>Details</summary>

## Key Features
- Model selection and upgrade guidance from current documentation

## Limitations
- Two scripts fetch official OpenAI documentation pages

## Related Resources
MCP-027.

## Notes
License: Apache-2.0 (skill folder; the repository root has no license file). Selective: with MCP-027.
</details>
