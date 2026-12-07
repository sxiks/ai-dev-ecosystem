---
id: SKL-069
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/heydamir/unslop]
---

# unslop (heydamir)

## Summary
Turns AI-looking web UI into a designed interface; used as a review complement on web projects.

## At a Glance

| | |
|---|---|
| Category | Skills · Design review · Domain: UI/UX design |
| Priority | Medium |
| Repository | https://github.com/heydamir/unslop (reviewed at `8091f22`) |
| Documentation | https://github.com/heydamir/unslop |
| Related ADRs | ADR-010 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Claude Code | Native | Documented, not tested: Claude Code plugin | — |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |

<details>
<summary>Details</summary>

## Key Features
- Ordered method to turn AI-looking web UI into a designed interface

## Limitations
- Web projects only
- CC BY 4.0: redistributed copies keep author, license, link and a note of changes

## Notes
License: CC BY 4.0 (ADR-010 allows CC BY for skills). Adopted on 2026-12-06 for web projects as a UI review complement, before the SKL-047 finish gate. Attribution kept in any copy the project redistributes.
</details>
