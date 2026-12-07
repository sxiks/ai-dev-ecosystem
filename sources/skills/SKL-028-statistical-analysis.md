---
id: SKL-028
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Statistical Analysis (K-Dense)

## Summary
Guided statistical analysis: test selection, assumption checks, effect sizes, power analysis and reporting.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Data analysis |
| Priority | Medium |
| Repository | https://github.com/K-Dense-AI/scientific-agent-skills — `skills/statistical-analysis/SKILL.md` (reviewed at `4c84072`) |
| Documentation | https://github.com/K-Dense-AI/scientific-agent-skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python helper for assumption checks |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python helper for assumption checks |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python helper for assumption checks |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python helper for assumption checks |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python helper for assumption checks |

<details>
<summary>Details</summary>

## Key Features
- Test selection guide and quick reference
- Assumption checking and what to do when assumptions fail
- Worked t-test, ANOVA and regression with diagnostics

## Limitations
- Reports in APA style by default
- Long skill (about 3,100 words)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (K-Dense-AI/scientific-agent-skills: 7.5).

## Notes
License: MIT.

</details>
