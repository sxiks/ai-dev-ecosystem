---
id: PLT-002
kind: component
research_status: reviewed
decision: adopted
evidence:
  - "https://github.com/anthropics/claude-code"
---

# Claude Code

## Summary
AI coding environment used for agent-assisted development and research execution.

## At a Glance

| | |
|---|---|
| Category | Platform |
| Priority | High |
| Repository | https://github.com/anthropics/claude-code |
| Documentation | https://code.claude.com/docs |
| Related ADRs | ADR-001 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Platform-Specific | Platform resource: describes one platform | High |
| Claude Code | Native | Platform resource (self) | Native |
| Codex CLI | Platform-Specific | Platform resource: describes one platform | Medium |
| Gemini CLI | Platform-Specific | Platform resource: describes one platform | Low |
| Grok Build | Platform-Specific | Platform resource: describes one platform | High |

## Component Organization

Documented, not tested (ADR-005, sections 4 and 5). Sources consulted on 2026-11-18. This section records locations, formats, discovery rules and scope only; installation steps belong to the setup automation (ADR-007), not to this section. "Not documented" means that no official source for that item was found in this review.

| Component | Project scope | User scope | Format and discovery | Source |
|-----------|---------------|------------|----------------------|--------|
| Instruction files | `CLAUDE.md` (project root or `.claude/CLAUDE.md`); `CLAUDE.local.md` (private, project root); `AGENTS.md` (project root, `.claude/` or any directory); `.claude/rules/` (subdirectories allowed) | `~/.claude/CLAUDE.md`; `~/.claude/rules/` | Markdown. CLAUDE.md files are additive: files from the working directory upward load at launch, nested ones load when their subdirectory is accessed. Rules can be scoped to file paths with `paths` front matter. | https://code.claude.com/docs/en/claude-directory · https://code.claude.com/docs/en/features-overview |
| Skills | `.claude/skills/<name>/SKILL.md` | `~/.claude/skills/` | Directory with `SKILL.md`. Descriptions load at session start, full content when used. Same name at several levels: managed > user > project. Plugin skills are namespaced (`/plugin-name:skill`). | https://code.claude.com/docs/en/claude-directory · https://code.claude.com/docs/en/features-overview |
| Agents and subagents | `.claude/agents/*.md` | `~/.claude/agents/` | Markdown files. Same name at several levels: managed > CLI flag > project > user > plugin. | https://code.claude.com/docs/en/claude-directory · https://code.claude.com/docs/en/features-overview |
| Subagent behavior (RPT-014, 2026-12-07) | — | — | Built-in subagents Explore and Plan (read-only), general-purpose, `claude`, `statusline-setup`, `claude-code-guide` and `web-fetch`. Delegation is automatic from `description`, by name, by `@agent-<name>` or for a whole session with `--agent`. Nesting up to three levels (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`); at least 20 concurrent subagents; custom subagents start in the background by default. Front matter includes `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort` and `isolation`; plugin subagents ignore `hooks`, `mcpServers` and `permissionMode`. | https://code.claude.com/docs/en/sub-agents.md |
| Plugins | Not documented at a project path | Installed plugins in `~/.claude/plugins` | Manifest `.claude-plugin/plugin.json`. A plugin bundles skills, hooks, subagents and MCP servers, and is distributed through marketplaces. | https://code.claude.com/docs/en/claude-directory · https://code.claude.com/docs/en/skills · https://code.claude.com/docs/en/features-overview |
| MCP servers | `.mcp.json` at the project root (not inside `.claude/`) | `~/.claude.json` (user and local scopes) | Same server name at several scopes: local > project > user. | https://code.claude.com/docs/en/claude-directory · https://code.claude.com/docs/en/features-overview |
| Mods | Inside the plugin that ships them | Inside the plugin that ships them | TypeScript or JavaScript functions that observe, rewrite or answer Claude Code events (tool calls, prompts, interface). They are not sandboxed. Row added on 2026-12-01. | https://code.claude.com/docs/en/plugins/mods/overview · https://claude.com/blog/claude-code-mods |

- If `CLAUDE_CONFIG_DIR` is set, every `~/.claude` path lives under that directory instead.
- Hooks have no separate file; they are configured under the `hooks` key of `.claude/settings.json` or `~/.claude/settings.json`.

### Setup test 2026-12-08 (Claude Code 2.1.339, T-127)

On two test machines with a Claude subscription:

- An `env` block in `~/.claude/settings.json` with `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN` and `ANTHROPIC_MODEL`, left by an earlier gateway setup, took precedence over the claude.ai login: the header showed API usage billing, every request failed with 401 and new sessions used the forced model. Removing the three keys fixed it. Check that block before logging in.
- Plugins were installed with `/plugin install`; one command per message (several lines pasted together ran only the first). A plugin whose packages use a yarn or pnpm lockfile is installed without those packages (seen with SKL-068).
- `engram setup claude-code` registered the Engram MCP server in `~/.claude.json` with the binary's absolute path and offered to add the Engram tools to the permission allowlist (MCP-028).
- Automatic compaction now defaults to about 400K tokens (`/autocompact` changes it).
- Sonnet 5.5 searched the repository with its tools and answered correctly; the agent listed the Engram tools, and Superpowers (ECO-002) and Understand Anything (SKL-068) were active.

### Round 1 smoke test 2026-12-08 (T-104)

Tested on GPU workstation profile, 2026-12-08: Claude Code 2.1.339 asked whether to trust the folder on first open, read `AGENTS.md` and followed it. With no `permissions.defaultMode` set, the default auto mode ran shell commands it judged low-risk without approval, including one that creates a file. Choose a permission mode before real use.

Settings applied after round 1 in `~/.claude/settings.json`: `permissions.defaultMode` set to `default` (Manual mode: asks before most actions that edit files, run shell commands or reach the network); `permissions.allow` extended with `Bash(ls)`, `Bash(ls *)`, `Bash(pwd)`, `Bash(git status)`, `Bash(git status *)`, `Bash(git diff)`, `Bash(git diff *)`, `Bash(git log)`, `Bash(git log *)`, `Bash(git show *)` and `Bash(git branch)`; `permissions.deny` with `Bash(git push --force *)` and `Bash(git push -f *)`. Tested on GPU workstation profile, 2026-12-08: `git status` ran without a prompt; `touch` and `ls && touch` both asked first. Shift+Tab changes the mode for one session.

Round 2 (Tested on light laptop profile, 2026-12-08): Claude Code read `AGENTS.md`, asked before `touch` (declined) and MOD-001 blocked `git reset --hard`. That machine had Opus 5.5 selected; ADR-020 puts Sonnet 5.5 as `main` for a Claude subscription.

### Bash sandbox (documented, not tested)

Claude Code has a built-in sandbox for shell commands (https://code.claude.com/docs/en/sandboxing): on Linux it uses bubblewrap for filesystem isolation and socat to route network traffic through its proxy, both installed with the distribution's package manager. `/sandbox` shows missing dependencies and chooses the mode: auto-allow (sandboxed commands run without a prompt) or regular permissions (prompts stay). By default sandboxed commands write only to the working directory and the session temporary directory, and a new network domain asks for approval. If the sandbox cannot start, Claude Code warns and runs commands without it unless `sandbox.failIfUnavailable` is `true`. It is the third guard layer after permission rules and MOD-001 CC Safety Net.

In Claude Code 2.1.340 the `/agents` wizard was removed: subagents are created by asking Claude or by editing `.claude/agents/` (project) or `~/.claude/agents/` (all projects) directly. Custom subagents ran in the background and returned their result to the main session (pilot of T-135, 2026-12-08).

Global agents (Tested on GPU workstation and light laptop profiles, 2026-12-08, T-135): with the same 19 rendered files in `~/.claude/agents/`, Claude Code listed them next to its built-in subagents and the agents of the Understand Anything plugin.

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Target platform of the knowledge base (ADR-005; OpenCode means OpenCode 2, ADR-012). Its Component Organization section was reviewed on 2026-11-18.


## Purpose
AI coding agent for software development from the terminal. Target platform of the knowledge base.

## Key Features
- Agent execution environment
- Tool calling capabilities
- MCP compatibility (via integrations)
- Code generation and refactoring support

## Advantages
- Strong reasoning model integration
- High-quality code generation
- Good for research phase execution

## Limitations
- External platform dependency
- Limited local customization

## Knowledge Extraction Score
9/10

## Architectural Role
Target platform with the same compatibility priority as the other four; it may become the primary platform (AD-5).

## Recommended Usage
Determined per component by the Platform Compatibility matrices (ADR-005).

## Adoption Note (recorded before ADR-004, without supporting evidence)
Secondary platform adopted

## Related Resources
RPT-001

## Notes
Previous note (before AD-5): used for research and validation phases, not as execution layer. Superseded by research/research-environment.md v1.1 (removed on 2026-12-07, ADR-022).

Official Documentation previously recorded as https://docs.anthropic.com/ (changed on 2026-11-18, T-115).

</details>
