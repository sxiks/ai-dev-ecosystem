---
id: SKL-030
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Jupyter Notebook (OpenAI)

## Summary
Creates and edits Jupyter notebooks for experiments, explorations and tutorials from bundled templates.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Data analysis |
| Priority | Medium |
| Repository | https://github.com/openai/skills — `skills/.curated/jupyter-notebook/SKILL.md` (reviewed at `49f948f`) |
| Documentation | https://github.com/openai/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python helper |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python helper |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python helper |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python helper |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python helper |

<details>
<summary>Details</summary>

## Key Features
- Decision tree and workflow
- Helper script `new_notebook.py` and templates
- Conventions for temporary and output files

## Limitations
- Ships Codex metadata (`agents/`) that other platforms ignore

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (openai/skills: 6.6).

## Notes
License: Apache 2.0.

</details>
