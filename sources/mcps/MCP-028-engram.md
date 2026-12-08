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
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5, Engram 3.7.2): `engram setup opencode` registered the MCP server and installed the `engram.ts` plugin; the server connected, the plugin loaded without errors and agents listed and called the `mem_*` tools. Round 1 (Tested on GPU workstation profile, 2026-12-08): a note saved from OpenCode was found from Claude Code and, after Git Sync, from OpenCode on the light laptop profile | — |
| Claude Code | Fully Compatible | Tested 2026-12-08 (Claude Code 2.1.339, Engram 3.7.2): `engram setup claude-code` installed the plugin, registered the MCP server in `~/.claude.json` and added the Engram tools to the permission allowlist on request; the server connected and agents listed the `mem_*` tools | — |
| Codex CLI | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Gemini CLI | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |
| Grok Build | Fully Compatible | Documented, not tested: `engram setup <platform>` is documented | — |

<details>
<summary>Details</summary>

## Key Features
- 27 MCP tools: save, search, timeline, sessions
- Git Sync between machines, tested on 2026-12-08 through a private repository: `engram sync --all` exports every project's sessions and observations, without prompts, to `.engram/` (compressed chunks and `manifest.json`); `engram sync --import` reads them on the other machine; `engram sync --status` compares local and remote chunks
- Obsidian export (beta)

## Limitations
- Cloud mode sends memory out: keep it off
- The agent can save secrets into memory if told to
- `engram setup opencode` (3.7.2) also adds the OpenCode 1 terminal plugin `opencode-subagent-statusline` to `tui.json`; it does not load on OpenCode 2 and must be removed from `cli.json` (PLT-001, migration test). Re-running the setup adds it again
- The setup writes the binary's absolute path into the MCP registration: after moving the binary (for example to a package manager), run the setup again
- Git Sync: two machines that export before pulling each other's commit conflict on `manifest.json`; join both chunk lists to solve it. Sync one machine at a time: pull and import, then export, commit and push
- Git Sync chunks are compressed, so secret scanners such as gitleaks do not see inside them: keep the sync repository private and never export inside a project repository

## Notes
License: MIT. Reviewed for OpenCode 2 in ADR-012. Local mode only.
</details>
