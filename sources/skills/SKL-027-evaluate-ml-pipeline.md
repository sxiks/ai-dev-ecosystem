---
id: SKL-027
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Evaluate ML Pipeline (Probabl)

## Summary
Evaluates one scikit-learn-compatible learner with the locked validation scheme and saves structured skore reports.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Machine learning |
| Priority | Medium |
| Repository | https://github.com/probabl-ai/skills — `skills/evaluate-ml-pipeline/SKILL.md` (reviewed at `23ebe65`) |
| Documentation | https://github.com/probabl-ai/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references, templates and evals |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references, templates and evals |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references, templates and evals |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references, templates and evals |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references, templates and evals |

<details>
<summary>Details</summary>

## Key Features
- Pre-flight checks before any code
- Persists the report and records where it is
- Ships evals and templates

## Limitations
- Uses skore; depends on the decisions recorded by `frame-ml-problem` when present

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (probabl-ai/skills: 7.5).

## Notes
License: BSD 3-Clause.

</details>
