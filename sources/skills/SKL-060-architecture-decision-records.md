---
id: SKL-060
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# architecture-decision-records (wshobson)

## Summary
Writes architecture decision records with templates, including deprecation and RFC variants.

## At a Glance

| | |
|---|---|
| Category | Skills · Documentation · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/documentation-generation/skills/architecture-decision-records` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents/tree/main/plugins/documentation-generation |
| Related ADRs | ADR-010 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |

<details>
<summary>Details</summary>

## Key Features
- Decision templates

## Limitations
- Use the repository's own ADR template (`templates/decisions/adr-template.md`)

## Notes
License: MIT.
</details>
