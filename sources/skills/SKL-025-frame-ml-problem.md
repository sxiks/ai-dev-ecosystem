---
id: SKL-025
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Frame ML Problem (Probabl)

## Summary
Records the problem, deployment setting, metric, baseline and folds before any model code, asking every missing decision at once.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Machine learning |
| Priority | Medium |
| Repository | https://github.com/probabl-ai/skills — `skills/frame-ml-problem/SKILL.md` (reviewed at `23ebe65`) |
| Documentation | https://github.com/probabl-ai/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references and evals; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references and evals; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references and evals; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references and evals; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references and evals; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Procedure with stop conditions and fallback
- Writes no model code; locks the decisions the next skills use
- Ships evals (`evals/`)

## Limitations
- Part of a workflow; works alone, and mentions companion skills only when installed

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (probabl-ai/skills: 7.5).

## Notes
License: BSD 3-Clause.

</details>
