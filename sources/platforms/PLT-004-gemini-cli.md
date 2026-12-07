---
id: PLT-004
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence:
  - "https://github.com/google-gemini/gemini-cli"
---

# Gemini CLI

## Summary
AI-assisted development environment based on Google Gemini models for coding and reasoning tasks.

## At a Glance

| | |
|---|---|
| Category | Platform |
| Priority | High |
| Repository | https://github.com/google-gemini/gemini-cli |
| Documentation | https://geminicli.com/docs |
| Related ADRs | ADR-001 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Platform-Specific | Platform resource: describes one platform | Medium |
| Claude Code | Platform-Specific | Platform resource: describes one platform | Medium |
| Codex CLI | Platform-Specific | Platform resource: describes one platform | Medium |
| Gemini CLI | Native | Platform resource (self) | Native |
| Grok Build | Platform-Specific | Platform resource: describes one platform | Medium |

## Component Organization

Documented, not tested (ADR-005, sections 4 and 5). Sources consulted on 2026-11-18. This section records locations, formats, discovery rules and scope only; installation steps belong to the setup automation (ADR-007), not to this section. "Not documented" means that no official source for that item was found in this review.

| Component | Project scope | User scope | Format and discovery | Source |
|-----------|---------------|------------|----------------------|--------|
| Instruction files | `GEMINI.md` in the workspace directories and their parent directories | `~/.gemini/GEMINI.md` | Markdown, loaded and concatenated with every prompt. Just-in-time: when a tool accesses a file or directory, `GEMINI.md` files in that directory and its ancestors up to a trusted root are loaded. Other names (for example `AGENTS.md`) via `context.fileName` in `settings.json` (a string or a list). Upward search stops at `context.memoryBoundaryMarkers` (default `.git`). | https://geminicli.com/docs/cli/gemini-md · https://geminicli.com/docs/reference/configuration |
| Skills | `.gemini/skills/` or the `.agents/skills/` alias | `~/.gemini/skills/` or the `~/.agents/skills/` alias | Directory with `SKILL.md`. Extensions can also bundle skills. | https://geminicli.com/docs/cli/creating-skills |
| Agents and subagents | `.gemini/agents/` | `~/.gemini/agents/` (confirmed by the official subagents page, 2026-12-07) | Markdown files with YAML front matter. Extensions can bundle subagents in an `agents/` directory. | https://developers.googleblog.com/subagents-have-arrived-in-gemini-cli/ · https://geminicli.com/docs/extensions/reference |
| Subagent behavior (RPT-014, 2026-12-07) | — | — | Built-in subagents `codebase_investigator`, `cli_help`, `generalist` and `browser_agent` (disabled by default). Front matter: `name` and `description` required; `kind`, `tools` (wildcards), `mcpServers`, `model` (default `inherit`), `temperature`, `max_turns` (30) and `timeout_mins` (10). Automatic delegation or `@name`. Subagents cannot call other subagents. On by default; `experimental.enableAgents` turns them off. The user-scope folder `~/.gemini/agents/` is confirmed by the official page. | https://geminicli.com/docs/core/subagents.md |
| Extensions | Not documented | `~/.gemini/extensions/<name>/` | Manifest `gemini-extension.json` (`name`, `version`, `description`, `mcpServers`, `contextFileName`, `excludeTools`, `settings`, `themes`, `plan`, `migratedTo`). Bundled components: `skills/<name>/SKILL.md`, `agents/*.md` (preview), `commands/*.toml`, `hooks/hooks.json`, and `GEMINI.md` (loaded when `contextFileName` is not set). | https://geminicli.com/docs/extensions/reference |
| MCP servers | `.gemini/settings.json` | `~/.gemini/settings.json` | Key `mcpServers.<SERVER_NAME>`. Extensions declare servers in the `mcpServers` field of their manifest. | https://geminicli.com/docs/reference/configuration · https://geminicli.com/docs/extensions/reference |

- Settings precedence, lowest to highest: default values, system defaults file, user, project, system settings file (`/etc/gemini-cli/settings.json` on Linux), environment variables, command-line arguments.

<details>
<summary>Details</summary>

## Review 2026-12-06 (RPT-013 §4)
- From 2026-06-18 Gemini CLI no longer serves the free Google sign-in, AI Pro and Ultra individual accounts; Google states it stays accessible with paid Gemini API keys and enterprise keys (Google Developers Blog, 2026-05-19). The Gemini CLI quota page still lists an unpaid API-key tier (250 requests a day, Flash only): the two official sources disagree, unverified until tested.
- Stays a target platform, accessed with an API key; last in the Phase 8 setup order. The code stays Apache-2.0. Closed-source alternative recorded as PLT-017 Antigravity CLI (reference).

## Review 2026-12-03 (Phase 5 closure, T-114)
- Target platform of the knowledge base (ADR-005; OpenCode means OpenCode 2, ADR-012). Its Component Organization section was reviewed on 2026-11-18.


## Purpose
AI coding agent based on Google Gemini models, used from the terminal. Target platform of the knowledge base.

## Key Features
- Large context reasoning
- Code generation support
- API-based integration
- Multimodal capabilities

## Advantages
- Strong long-context handling
- Good reasoning capabilities
- Google ecosystem integration

## Limitations
- Less mature developer tooling ecosystem
- Dependency on external API

## Knowledge Extraction Score
7/10

## Architectural Role
Target platform with the same compatibility priority as the other four; it may become the primary platform (AD-5).

## Recommended Usage
Determined per component by the Platform Compatibility matrices (ADR-005).

## Adoption Note (recorded before ADR-004, without supporting evidence)
Optional

## Related Resources
RPT-001

## Notes
Previous note (before AD-5): not part of primary execution stack. Superseded by research/research-environment.md v1.1 (now docs/setup/workstation.md).

Official Documentation previously recorded as https://github.com/google-gemini/gemini-cli (changed on 2026-11-18, T-115).

</details>
