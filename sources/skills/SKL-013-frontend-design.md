---
id: SKL-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Frontend Design (Anthropic)

## Summary
Guidance for distinctive visual design of new or reworked interfaces: grounded in the subject, deliberate typography, self-critique.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: UI/UX design |
| Priority | High |
| Repository | https://github.com/anthropics/skills — `skills/frontend-design/SKILL.md` (reviewed at `6e83444`) |
| Documentation | https://github.com/anthropics/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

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
- Ground the design in the subject matter
- Design principles: hero, typography, type scale, line length
- Process: plan, review against the brief, build, critique; restraint

## Limitations
- Aesthetic guidance, not a component library

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (anthropics/skills: 7.9).

## Notes
License: Apache 2.0.

</details>
