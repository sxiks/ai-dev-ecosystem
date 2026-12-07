---
id: SKL-029
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Scientific Visualization (K-Dense)

## Summary
Truthful, accessible figures with Matplotlib, Seaborn or Plotly: honest encoding, accessibility and explicit export.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Data analysis |
| Priority | Medium |
| Repository | https://github.com/K-Dense-AI/scientific-agent-skills — `skills/scientific-visualization/SKILL.md` (reviewed at `4c84072`) |
| Documentation | https://github.com/K-Dense-AI/scientific-agent-skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python tools (palette audit, export, metadata) |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python tools (palette audit, export, metadata) |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python tools (palette audit, export, metadata) |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python tools (palette audit, export, metadata) |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python tools (palette audit, export, metadata) |

<details>
<summary>Details</summary>

## Key Features
- Non-negotiable guardrails: never alter, hide or invent data
- Six-step workflow from evidence to review
- Bundled tools to audit palettes and image metadata

## Limitations
- Oriented to publication figures; dashboards are out of scope

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (K-Dense-AI/scientific-agent-skills: 7.5).

## Notes
License: MIT.

</details>
