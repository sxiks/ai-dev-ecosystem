---
id: MOD-003
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# Agent Notifications

## Summary
Desktop notifications for coding agents when they finish or need input, on macOS, Linux and Windows.

## At a Glance

| | |
|---|---|
| Category | Mods · Cross-environment notifications · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/777genius/agent-notifications (reviewed at `8bd295d`) |
| Documentation | https://github.com/777genius/agent-notifications#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: one plugin for OpenCode 1 and OpenCode 2 (README; `docs/opencode-notifications.md`; ADR-012) | — |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README) | — |
| Grok Build | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README) | — |

<details>
<summary>Details</summary>

## Key Features
- Supports Claude Code, Codex CLI, OpenCode, Gemini CLI, Cursor CLI, Qoder and Pi
- Installer that lets you choose the agents to configure

## Adapter Requirements
Installed with the source's installer for each selected agent.

## Limitations
- GPL-3.0: modified copies that are redistributed must stay GPL; using it unchanged has no such obligation (maintainer decision of 2026-12-02)
- The OpenCode guide targets OpenCode 1

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: GPL-3.0.

</details>
