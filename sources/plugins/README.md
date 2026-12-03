# Plugins

## Resource Index

| ID | Resource | Summary |
|----|----------|---------|
| PLG-001 | [Claude Official Plugins](./PLG-001-claude-plugins-official.md) | Official plugin ecosystem providing extensibility for Claude-based workflows. |
| PLG-002 | [Claude Mem](./PLG-002-claude-mem.md) | Memory persistence plugin for maintaining contextual state across sessions. |
| PLG-003 | [CC Safety Net](./PLG-003-cc-safety-net.md) | Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs. |
| PLG-004 | [Plannotator](./PLG-004-plannotator.md) | Local, browser-based review surface for plans and code from coding agents, with replies sent back to the agent. |
| PLG-005 | [Agent Notifications](./PLG-005-agent-notifications.md) | Desktop notifications for coding agents when they finish or need input, on macOS, Linux and Windows. |
| PLG-006 | [token-weather (Claude Code mod)](./PLG-006-token-weather.md) | Official sample mod that draws a forecast of the context window above the prompt. |
| PLG-007 | [blast-radius (Claude Code mod)](./PLG-007-blast-radius.md) | Official sample mod that holds a risky shell command, such as `rm -rf` or a force push, shows what it would change and asks to proceed or cancel. |
| PLG-008 | [replay-theater (Claude Code mod)](./PLG-008-replay-theater.md) | Official sample mod that adds a `/replay` command to step through the file edits Claude made in the last turn. |
| PLG-009 | [Flightdeck (Claude Code mod)](./PLG-009-flightdeck.md) | Live dashboard of context, cost, permission checks and subagents, without changing tool calls. |
| PLG-010 | [Filetree (Claude Code mod)](./PLG-010-claude-code-filetree.md) | File tree with Git status that highlights files as Claude reads or edits them; selecting a file passes its path to Claude. |
| PLG-011 | [Theme Examples (Claude Code desktop)](./PLG-011-theme-examples.md) | Official plugin with thirty-eight scenes to paint behind the Claude Code desktop window, light and dark. |
| PLG-012 | [OpenCode Quota](./PLG-012-opencode-quota.md) | Quota toasts and token tracking for OpenCode sessions. |
| PLG-013 | [OpenCode Dir Tree TUI](./PLG-013-opencode-dir-tree-tui.md) | File tree sidebar for the OpenCode terminal with Git changes and quick file actions. |
| PLG-014 | [OpenCode Light Themes](./PLG-014-opencode-light-themes.md) | Curated collection of 21 light color themes for OpenCode. |
| PLG-015 | [Pyright LSP (official plugin)](./PLG-015-pyright-lsp.md) | Python language server (Pyright) for type checking and code intelligence in Claude Code. |
| PLG-016 | [TypeScript LSP (official plugin)](./PLG-016-typescript-lsp.md) | TypeScript and JavaScript language server for code intelligence in Claude Code. |
| PLG-017 | [Security Guidance (official plugin)](./PLG-017-security-guidance.md) | Security review of generated code: pattern-based warnings on edits, model review of the diff when Claude stops, and a commit reviewer. |
| PLG-018 | [Hookify (official plugin)](./PLG-018-hookify.md) | Creates hooks that prevent unwanted behaviors by analyzing conversation patterns. |
| PLG-019 | [CLAUDE.md Management (official plugin)](./PLG-019-claude-md-management.md) | Tools to audit and improve CLAUDE.md files and keep project memory current. |
| PLG-020 | [Session Report (official plugin)](./PLG-020-session-report.md) | Generates an HTML report of Claude Code session usage: tokens, cache efficiency, subagents, skills and the most expensive prompts. |

---

Generated automatically by `scripts/update_indexes.sh`.
