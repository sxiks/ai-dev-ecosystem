---
id: SKL-050
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# Hallmark

## Summary
Design skill for new websites and pages that look designed, not generated; not meant for existing designs.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design |
| Priority | Low |
| Repository | https://github.com/Nutlope/hallmark (reviewed at `04977e1`) |
| Documentation | https://github.com/Nutlope/hallmark#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Skill with bundled scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Skill with bundled scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Skill with bundled scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Skill with bundled scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Skill with bundled scripts |

<details>
<summary>Details</summary>

## Key Features
- New-site design rules

## Limitations
- Overlaps with SKL-037
- Bundled scripts

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-037.

## Notes
License: MIT. Reference.
</details>
