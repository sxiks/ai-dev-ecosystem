---
id: SKL-057
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# living-docs-governance (ECC)

## Summary
Keeps a long-lived project's documentation from rotting: gives existing documents constitution, map, status and history roles and points the agent harness to those canonical sources.

## At a Glance

| | |
|---|---|
| Category | Skills · Documentation organization · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/affaan-m/everything-claude-code — `skills/living-docs-governance` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/everything-claude-code/tree/main/skills/living-docs-governance |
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
- Roles for existing documents instead of new ones

## Limitations
- Instruction-only

## Related Resources
SKL-056.

## Notes
License: MIT. Matches the repository's zero-duplication principle.
</details>
