---
id: SKL-024
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# LLM Evaluation (wshobson)

## Summary
Evaluation of LLM applications with automated metrics, human evaluation and LLM-as-judge.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: AI engineering |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/llm-application-dev/skills/llm-evaluation/SKILL.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Automated metrics, human evaluation, LLM-as-judge
- Quick start
- Detailed patterns in references

## Limitations
- Short entry point; most content is in references

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (wshobson/agents: 8.1).

## Notes
License: MIT.

</details>
