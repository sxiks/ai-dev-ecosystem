---
id: SKL-065
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/emilkowalski/skills]
---

# break-ui (Emil Kowalski)

## Summary
Renders a component with worst-case data to find layout and content failures.

## At a Glance

| | |
|---|---|
| Category | Skills · UI testing · Domain: Frontend |
| Priority | Medium |
| Repository | https://github.com/emilkowalski/skills — `skills/break-ui` (reviewed at `f2a50de`) |
| Documentation | https://github.com/emilkowalski/skills |
| Related ADRs | ADR-010 |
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
- Long, empty, non-Latin and extreme data cases

## Limitations
- Web components

## Notes
License: MIT.
</details>
