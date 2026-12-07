---
id: SKL-048
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# Taste Skill

## Summary
Design taste skill for frontend output, with a large bundle of references and scripts.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design |
| Priority | Low |
| Repository | https://github.com/Leonxlnx/taste-skill (reviewed at `952435f`) |
| Documentation | https://github.com/Leonxlnx/taste-skill#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Large bundle with scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Large bundle with scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Large bundle with scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Large bundle with scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Large bundle with scripts |

<details>
<summary>Details</summary>

## Key Features
- Design taste rules

## Limitations
- Overlaps with SKL-037 and SKL-013
- About 1,600 files, 150 scripts

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-037.

## Notes
License: MIT. Reference.
</details>
