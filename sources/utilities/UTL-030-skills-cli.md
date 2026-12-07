---
id: UTL-030
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/vercel-labs/skills]
---

# skills CLI (vercel-labs/skills)

## Summary
Installs a skill from a repository into the skill folders of several coding agents.

## At a Glance

| | |
|---|---|
| Category | Utilities · Installer · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/vercel-labs/skills (reviewed at `188e876`) |
| Documentation | https://github.com/vercel-labs/skills |
| Related ADRs | ADR-014 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: writes the platform's skill folder (`--agent`) | — |
| Claude Code | Fully Compatible | Documented, not tested: writes the platform's skill folder (`--agent`) | — |
| Codex CLI | Fully Compatible | Documented, not tested: writes the platform's skill folder (`--agent`) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: writes the platform's skill folder (`--agent`) | — |
| Grok Build | Fully Compatible | Documented, not tested: writes the platform's skill folder (`--agent`) | — |

<details>
<summary>Details</summary>

## Key Features
- OpenCode, Claude Code, Codex, Cursor and 75 more agents

## Limitations
- Telemetry on by default

## Notes
License: MIT. Selective: run with `DISABLE_TELEMETRY=1`, only after a SkillSpector scan.
</details>
