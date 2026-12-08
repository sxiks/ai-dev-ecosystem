---
id: PLT-001
kind: component
research_status: reviewed
decision: adopted
evidence:
  - "https://github.com/anomalyco/opencode"
  - "https://opencode.ai/docs/migrate-v1/"
  - "ADR-012"
---

# OpenCode

## Summary
Primary AI-native development environment used for agent-based coding workflows. The target version is OpenCode 2 (ADR-012); OpenCode 1 is out of scope.

## At a Glance

| | |
|---|---|
| Category | Platform |
| Priority | Critical |
| Repository | https://github.com/anomalyco/opencode (https://github.com/sst/opencode resolves to the same repository) |
| Documentation | https://opencode.ai/docs (OpenCode 2; the OpenCode 1 documentation is kept under https://opencode.ai/v1/docs/) |
| Related ADRs | ADR-001, ADR-012 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Native | Platform resource (self) | Native |
| Claude Code | Platform-Specific | Platform resource: describes one platform | High |
| Codex CLI | Platform-Specific | Platform resource: describes one platform | Medium |
| Gemini CLI | Platform-Specific | Platform resource: describes one platform | Medium |
| Grok Build | Platform-Specific | Platform resource: describes one platform | High |

## Component Organization

Documented, not tested (ADR-005, sections 4 and 5). OpenCode 2 documentation consulted on 2026-12-03 (ADR-012); the 2026-11-18 review covered the same locations. This section records locations, formats, discovery rules and scope only; installation steps and the recommended configuration belong to the setup automation (ADR-007) and ADR-012. "Not documented" means that no official source for that item was found in this review.

| Component | Project scope | User scope | Format and discovery | Source |
|-----------|---------------|------------|----------------------|--------|
| Instruction files | `AGENTS.md` in the project directory | `~/.config/opencode/AGENTS.md` | Markdown. Extra files, globs or URLs can be added with the `instructions` field. `CLAUDE.md` is used as a fallback, chosen per directory; `OPENCODE_DISABLE_CLAUDE_CODE` skips every `CLAUDE.md`. | https://opencode.ai/docs/rules/ · https://opencode.ai/docs/migrate-v1/ |
| Skills | `.opencode/skills/<id>/SKILL.md`; also `.claude/skills/` and `.agents/skills/` | `~/.config/opencode/skills/`; also `~/.claude/skills/` and `~/.agents/skills/` | Directory with `SKILL.md`; the path gives the skill ID. A skill without `description` is not offered to the model. Loaded with the `skill` tool or `@skill-id`; controlled by the `skill` permission. | https://opencode.ai/docs/skills/ |
| Agents and subagents | `.opencode/agents/<name>.md` | `~/.config/opencode/agents/` | Markdown with YAML front matter (`description`, `mode`, `model`, `permissions`, `steps`, `hidden`, `disabled`); the body is the system prompt. Also the `agents` key of the configuration. `tools`, `permission`, `prompt`, `temperature` and `maxSteps` are deprecated. Subagents run in a child session through the `subagent` tool, in the background. | https://opencode.ai/docs/agents/ |
| Subagent behavior (RPT-014, 2026-12-07) | — | — | Built-in subagents `general` (cannot launch more subagents) and `explore` (read-only); `build` and `plan` are primary agents. Custom agents default to `mode: primary`; `mode: subagent` or `all` makes them delegable through the `subagent` tool. Subagents run in background child sessions; no concurrency limit documented. `model` per agent; without it the parent's model is used. Parent `subagent` permissions limit which agents it may launch. | https://opencode.ai/docs/agents/ |
| Commands | `.opencode/commands/<name>.md` | `~/.config/opencode/commands/` | Markdown; `subagent` replaces `subtask`. Also the `commands` key. | https://opencode.ai/docs/migrate-v1/ |
| Plugins | `.opencode/plugins/` | `~/.config/opencode/plugins/` | JavaScript or TypeScript modules that export `Plugin.define({ id, setup })` (`@opencode/plugin`); terminal plugins use `@opencode/plugin/tui`. Packages, Git sources and local directories go in the `plugins` array (string or `{ package, options }`); terminal-only plugins go in `cli.json`. OpenCode 1 plugins do not load. | https://opencode.ai/docs/plugins/ · https://opencode.ai/v2/docs/build/plugins/migrate-v1 |
| MCP servers | `opencode.json(c)` or `.opencode/opencode.json(c)` | `~/.config/opencode/opencode.json(c)` | Servers under `mcp.servers.<name>`. Local: `type: local`, `command` array, `environment`. Remote: `type: remote`, absolute `url`, `headers`, `oauth`. `disabled: true` keeps a server configured but off. Secrets with `{env:NAME}`. | https://opencode.ai/docs/mcp-servers/ |
| Permissions | `permissions` in the project configuration | `permissions` in the user configuration; `agents.<id>.permissions` per agent | Ordered array of `{ action, resource, effect }` (`allow`, `ask`, `deny`); the last matching rule wins. Actions include `read`, `edit`, `shell`, `subagent`, `skill`, `webfetch`, `external_directory` and `<server>_<tool>` for MCP tools. Outside-project access is allowed unless a rule asks. | https://opencode.ai/docs/permissions/ |
| Themes | `.opencode/themes/<name>.json` | `~/.config/opencode/themes/` | OpenCode 2 format: a `base` token tree and `light` or `dark` hue palettes. Selected in `~/.config/opencode/cli.json` (`theme.name`). | https://opencode.ai/docs/themes/ |
| Language servers | — | — | Not available: `lsp` settings are accepted and kept, but no language server runs and no diagnostics are produced. | https://opencode.ai/docs/lsp/ |

- Configuration precedence, lowest to highest: global, project files from the farthest directory to the closest, system directory (`/etc/opencode` on Linux), managed settings. A discovered `.opencode` configuration overrides a direct `opencode.json(c)` in the same tree.
- The system directory (`/etc/opencode/`) can also hold `agents/`, `commands/`, `skills/` and `plugins/` for every user.
- Terminal client settings live in `~/.config/opencode/cli.json`, owned by the terminal client; on first start OpenCode 2 migrates the global `tui.json` once and leaves it unchanged.
- OpenCode 2 reads OpenCode 1 configuration files and normalizes their field names in memory (for example `permission` to `permissions`, `bash` to `shell`, `task` to `subagent`, `plugin` to `plugins`); new files are written in the OpenCode 2 shape.

### Migration test 2026-12-07 (OpenCode 2.4.5, T-127)

Moving an OpenCode 1 configuration to OpenCode 2 on two test machines:

- The OpenCode 2 installer replaced the OpenCode 1 binary and kept `~/.config/opencode`.
- MCP servers kept in the OpenCode 1 shape (`mcp.<name>` with `enabled`) were not listed by `opencode mcp list` ("No MCP servers configured"), despite the normalization above; after moving them under `mcp.servers` with `disabled: false` every server connected.
- OpenCode 1 plugins listed in `opencode.json` and an OpenCode 1 terminal plugin did not load. The terminal plugin had been copied into `cli.json` by the one-time `tui.json` migration and failed with "unable to resolve dependency tree" on every start until it was removed from `cli.json`; editing `tui.json` afterwards changed nothing.
- The background service (`opencode serve --service`) keeps the configuration it started with: after editing the configuration, stop it (it starts again with the next `opencode` command) or the old values stay in use.
- Provider credentials are managed with `opencode auth login`, `list` and `logout` and stored in OpenCode's SQLite database; keys from the OpenCode 1 `auth.json` were imported. `opencode models` and `opencode providers` are not OpenCode 2 subcommands.
- A model set on a built-in agent (`agents.explore.model`) kept the agent's read-only behavior.
- Local Ollama models were discovered without configuration as `ollama/<model>` (MDL-002).

### Round 1 smoke test 2026-12-08 (T-104)

Tested on GPU workstation profile, 2026-12-08: OpenCode 2.4.5 read `AGENTS.md` and followed it. With no `shell` rule in `permissions`, it ran shell commands without approval, including one that creates a file and, during a skill run, a global `npm install`. The `external_directory: ask` rule asked before every command that touched a folder outside the allowed one. Add `shell` rules before real use (ask by default, allow read-only commands).

Rules applied after round 1 (the last matching rule wins), after the existing `external_directory` and `read` rules:

| Action | Resource | Effect |
|--------|----------|--------|
| `shell` | `*` | `ask` |
| `shell` | `ls`, `ls *`, `pwd`, `git status*`, `git diff*`, `git log*`, `git show*`, `git branch` | `allow` |
| `shell` | `git push --force*`, `git push -f*` | `deny` |

`cat`, `head` and similar commands stay on `ask`: through the shell they could read a `.env` file that the `read` rule denies. Tested on GPU workstation profile, 2026-12-08: `git status` ran without a prompt; `touch` and `ls && touch` both asked first, so a chained command was not let through by the `ls` rule.

Round 2 (Tested on light laptop profile, 2026-12-08): with Gemini 3.5 Flash-Lite, OpenCode read `AGENTS.md` (answer in 1.4 s), asked before `touch` (declined) and MOD-001 blocked `git reset --hard`.

Global agents (Tested on GPU workstation and light laptop profiles, 2026-12-08, T-135): the 19 files rendered by `scripts/render_agents.py` (`--cross-cutting` and `--only AGT-014`) were copied into `~/.config/opencode/agents/` and the background service was restarted. Asked for its subagents, OpenCode listed the 19 names next to the built-in `explore` and `general`, with Gemini 3.5 Flash-Lite and with Nemotron 3.5 Lightning. On the light laptop profile Flash-Lite wrote one name wrongly (`agente-creator` for `agent-creator`); the file name was correct.

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Target platform of the knowledge base (ADR-005; OpenCode means OpenCode 2, ADR-012). Its Component Organization section was reviewed on 2026-11-18.


## Purpose
Primary execution environment for AI-assisted development workflows.

## Key Features
- Agent-based coding workflows
- MCP integration support
- Skill execution system
- Plugin extensibility
- CLI-driven interaction model
- OpenCode 2: one background service shared by the terminal, browser and desktop clients

## Advantages
- Core development environment
- High extensibility
- Strong integration with MCPs and agents

## Limitations
- Requires structured configuration
- Dependency on external skills/plugins ecosystem
- No language server runtime on OpenCode 2 (ADR-012)

## Knowledge Extraction Score
10/10

## Architectural Role
Primary execution layer

## Recommended Usage
Main environment for implementation phase after research approval

## Adoption Note (recorded before ADR-004, without supporting evidence)
Already adopted

## Related Resources
RPT-001

## Notes
All approved components must be validated against OpenCode compatibility first.

</details>
