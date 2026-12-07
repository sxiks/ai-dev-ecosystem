---
id: SKL-041
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# improve-ui (ibelick)

## Summary
Audits a product surface against its own design evidence and writes self-contained implementation plans; read-only on source.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design |
| Priority | Medium |
| Repository | https://github.com/ibelick/skills — `skills/improve-ui` (reviewed at `d6b14c3`) |
| Documentation | https://www.ui-skills.com |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Audits a product surface against its own design evidence and writes self-contained implementation plans; read-only on source.

## Limitations
- Instruction-only

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-013, SKL-037.

## Notes
License: MIT.
</details>
