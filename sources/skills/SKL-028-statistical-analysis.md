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

## Repository
https://github.com/K-Dense-AI/scientific-agent-skills — `skills/statistical-analysis/SKILL.md` (reviewed at `4c84072`)

## Official Documentation
https://github.com/K-Dense-AI/scientific-agent-skills#readme

## Category
Skills · Domain: Data analysis

## Priority
Medium

## Purpose
Guided statistical analysis: test selection, assumption checks, effect sizes, power analysis and reporting.

## Key Features
- Test selection guide and quick reference
- Assumption checking and what to do when assumptions fail
- Worked t-test, ANOVA and regression with diagnostics

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python helper for assumption checks |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python helper for assumption checks |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python helper for assumption checks |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python helper for assumption checks |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python helper for assumption checks |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Reports in APA style by default
- Long skill (about 3,100 words)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (K-Dense-AI/scientific-agent-skills: 7.5).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: MIT; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
