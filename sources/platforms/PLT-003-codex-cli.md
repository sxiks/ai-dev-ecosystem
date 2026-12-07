---
id: PLT-003
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence:
  - "https://github.com/openai/codex"
---

# Codex CLI

## Summary
CLI-based AI coding assistant designed for code generation and automation workflows.

## At a Glance

| | |
|---|---|
| Category | Platform |
| Priority | High |
| Repository | https://github.com/openai/codex |
| Documentation | https://developers.openai.com/codex |
| Related ADRs | ADR-001 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Platform-Specific | Platform resource: describes one platform | Medium |
| Claude Code | Platform-Specific | Platform resource: describes one platform | Medium |
| Codex CLI | Native | Platform resource (self) | Native |
| Gemini CLI | Platform-Specific | Platform resource: describes one platform | Medium |
| Grok Build | Platform-Specific | Platform resource: describes one platform | Medium |

## Component Organization

Documented, not tested (ADR-005, sections 4 and 5). Sources consulted on 2026-11-18. This section records locations, formats, discovery rules and scope only; installation steps belong to the setup automation (ADR-007), not to this section. "Not documented" means that no official source for that item was found in this review.

| Component | Project scope | User scope | Format and discovery | Source |
|-----------|---------------|------------|----------------------|--------|
| Instruction files | `AGENTS.md` in the repository root or nested directories | `~/.codex/AGENTS.md` | Markdown. | https://learn.chatgpt.com/codex/customization/overview |
| Skills | `.agents/skills` in the repository | `$HOME/.agents/skills` | Directory with `SKILL.md` (`name` and `description` required). Metadata is used for discovery; `SKILL.md` loads only when the skill is chosen. Skills can be enabled or disabled with `[[skills.config]]` entries in `~/.codex/config.toml`. | https://learn.chatgpt.com/codex/customization/overview · https://developers.openai.com/codex/skills |
| Agents and subagents | `.codex/agents/` | `~/.codex/agents/` | Standalone TOML files, one custom agent per file. Global subagent settings live under `[agents]` in the configuration. | https://developers.openai.com/codex/subagents |
| Subagent behavior (RPT-014, 2026-12-07) | — | — | Built-in agents `default`, `worker` and `explorer`. A custom agent file requires `name`, `description` and `developer_instructions`; `model`, `model_reasoning_effort`, `sandbox_mode`, `mcp_servers` and `skills.config` are optional and inherited when omitted. Codex does not delegate on its own: only when asked or when `AGENTS.md` or a skill asks for it. `[agents]`: `max_threads` (default 6), `max_depth` (default 1). Subagents inherit the sandbox policy; `/agent` switches threads. | https://developers.openai.com/codex/subagents · https://developers.openai.com/codex/concepts/subagents.md |
| Plugins | Not documented | Not documented | Plugins are the installable distribution unit for skills, optionally with MCP servers and app integrations. Manifest: `plugin.json` at the plugin root; `.codex-plugin/plugin.json` remains supported as a compatibility fallback. Marketplaces are added with `codex plugin marketplace add`. | https://developers.openai.com/codex/plugins/build · https://developers.openai.com/api/docs/guides/agents-api/tools/plugins |
| MCP servers | `.codex/config.toml` (trusted projects only) | `~/.codex/config.toml` | TOML tables `[mcp_servers.<name>]`. Transports: STDIO and Streamable HTTP. Servers provided by a plugin are controlled under `plugins.<plugin>.mcp_servers.<server>`. | https://developers.openai.com/codex/mcp |

- The `docs/` folder of https://github.com/openai/codex links to the web documentation above instead of containing it. Some `developers.openai.com/codex` pages redirect to `learn.chatgpt.com`.
- Fallback names for `AGENTS.md` and the plugin install location appear only in third-party sources consulted; they are not recorded here.

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Target platform of the knowledge base (ADR-005; OpenCode means OpenCode 2, ADR-012). Its Component Organization section was reviewed on 2026-11-18.


## Purpose
AI coding agent from OpenAI for software development from the terminal. Target platform of the knowledge base.

## Key Features
- CLI-based code generation
- API-driven workflow integration
- Automation support

## Advantages
- Strong API ecosystem
- Automation-friendly design

## Limitations
- Less integrated into agent ecosystems
- Requires API dependency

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
Previous note (before AD-5): not part of core workflow; supporting tasks only. Superseded by research/research-environment.md v1.1 (now docs/setup/workstation.md).

Official Documentation previously recorded as https://github.com/openai/codex (changed on 2026-11-18, T-115).

</details>
