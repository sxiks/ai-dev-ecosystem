---
id: MCP-028
kind: component
research_status: reviewed
decision: adopted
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
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5, Engram 3.7.2): `engram setup opencode` registered the MCP server and installed the `engram.ts` plugin; the server connected, the plugin loaded without errors and agents listed and called the `mem_*` tools | — |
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
- `engram setup opencode` (3.7.2) also adds the OpenCode 1 terminal plugin `opencode-subagent-statusline` to `tui.json`; it does not load on OpenCode 2 and must be removed from `cli.json` (PLT-001, migration test). Re-running the setup adds it again
- The setup writes the binary's absolute path into the MCP registration: after moving the binary (for example to a package manager), run the setup again

## Notes
License: MIT. Reviewed for OpenCode 2 in ADR-012. Local mode only.
</details>
