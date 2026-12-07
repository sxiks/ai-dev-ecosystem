---
id: SKL-075
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/affaan-m/ECC]
---

# Eval Harness (ECC)

## Summary
Eval-driven development: define capability and regression evals before coding and track reliability.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: AI engineering |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `skills/eval-harness/SKILL.md` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/ECC |
| Related ADRs | ADR-002, ADR-010 |
| Last review | 2026-12-06 |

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
- Code, model, rule and human graders
- pass@k tracking

## Limitations
- —

## Notes
License: MIT.
</details>
