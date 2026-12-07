---
id: MCP-028
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/Gentleman-Programming/engram]
---

# Engram

## Summary
Persistent, project-aware memory for coding agents: one Go binary with SQLite, MCP server, CLI and Git Sync.

## At a Glance

| | |
|---|---|
| Category | MCP servers · Memory · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/Gentleman-Programming/engram (reviewed at `11521f4`) |
| Documentation | https://github.com/Gentleman-Programming/engram |
| Related ADRs | ADR-011, ADR-012 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Claude Code | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Codex CLI | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Gemini CLI | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Grok Build | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |

<details>
<summary>Details</summary>

## Key Features
- 27 MCP tools: save, search, timeline, sessions
- Git Sync between machines
- Obsidian export (beta)

## Limitations
- Cloud mode sends memory out: keep it off
- The agent can save secrets into memory if told to

## Notes
License: MIT. Already installed on the workstation (docs/setup/workstation.md, ADR-012); version to be confirmed (T-89). Local mode only.
</details>
