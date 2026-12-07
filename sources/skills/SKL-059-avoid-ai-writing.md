---
id: SKL-059
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# avoid-ai-writing (wshobson)

## Summary
Audits and rewrites prose so it stops reading as machine-generated: READMEs, changelogs, release notes, pull request descriptions.

## At a Glance

| | |
|---|---|
| Category | Skills · Writing · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/avoid-ai-writing` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents/tree/main/plugins/avoid-ai-writing |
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
- Pattern catalog, word tiers and profiles

## Limitations
- Instruction-only

## Related Resources
SKL-062 (humanizer, reference).

## Notes
License: MIT.
</details>
