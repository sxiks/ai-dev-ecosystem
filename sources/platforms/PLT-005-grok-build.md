---
id: PLT-005
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence:
  - "https://cursor.com/docs/agent/subagents"
  - "https://cursor.com/docs/subagents"
  - "research/reports/RPT-014-subagents.md"
  - "ADR-021"
---

# Grok Build (formerly Cursor)

## Summary
AI code editor and agent app, named Cursor until 2026-11-30, with an agent mode and custom subagents; target platform of the knowledge base.

## At a Glance

| | |
|---|---|
| Category | Platform |
| Priority | High |
| Repository | Not documented (no public source repository identified) |
| Documentation | https://cursor.com/docs |
| Related ADRs | ADR-005, ADR-021 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Platform resource: describes one platform | — |
| Claude Code | Platform-Specific | Platform resource: describes one platform | — |
| Codex CLI | Platform-Specific | Platform resource: describes one platform | — |
| Gemini CLI | Platform-Specific | Platform resource: describes one platform | — |
| Grok Build | Native | Platform resource (self) | — |

## Component Organization

Documented, not tested (ADR-005, sections 4 and 5). Sources consulted on 2026-11-18. This section records locations, formats, discovery rules and scope only; installation steps belong to the setup automation (ADR-007), not to this section. "Not documented" means that no official source for that item was found in this review.

| Component | Project scope | User scope | Format and discovery | Source |
|-----------|---------------|------------|----------------------|--------|
| Instruction files | Project rules in `.cursor/rules/` (`.mdc` files; plain `.md` files there are ignored; subfolders allowed); `AGENTS.md` in the project root and subdirectories | User rules set in the Customize page (not stored as files) | `AGENTS.md` is plain Markdown without front matter; nested files combine with parent ones and the more specific file wins. Team rules are managed from the Cursor dashboard (Team and Enterprise plans). | https://cursor.com/docs/rules.md · https://cursor.com/docs/customize-cursor.md |
| Skills | `.agents/skills/` and `.cursor/skills/`, also in nested project subdirectories (for example `apps/web/.cursor/skills/`) | `~/.agents/skills/` and `~/.cursor/skills/` | Directory with `SKILL.md`. For compatibility, skills are also loaded from Claude and Codex directories. | https://cursor.com/docs/skills.md · https://cursor.com/docs/agent/commands |
| Agents and subagents | `.cursor/agents/`; also reads `.claude/agents/` and `.codex/agents/` | Not documented in the sources consulted | Markdown files with YAML front matter. | https://cursor.com/docs/agent/subagents |
| Subagent behavior (RPT-014, 2026-12-07) | `.cursor/agents/`, `.claude/agents/`, `.grok/agents/` (Grok compatibility, when third-party imports are on); the context page also lists `.codex/agents/` | `~/.cursor/agents/`, `~/.claude/agents/`, `~/.grok/agents/` (editor only); the CLI and Cloud Agents do not read the home folder | Front matter `name`, `description`, `model` (`inherit`, `fast` or a model ID), `readonly` and `is_background`. Delegation is automatic. `.cursor/` wins over `.claude/` and `.grok/` on name conflicts. Forum reports (not official) describe the `model` field being ignored in some cases and `readonly` not applied to plugin subagents (October 2026). | https://cursor.com/docs/subagents · https://cursor.com/docs/context/subagents |
| Plugins | Not documented | Not documented | Two formats. Agent Plugins (open standard): `plugin.json` at the plugin root; packages skills and MCP servers. Cursor Plugins: `.cursor-plugin/plugin.json`; packages rules, skills, agents, commands, MCP servers and hooks. | https://cursor.com/docs/plugins |
| MCP servers | `.cursor/mcp.json` | `~/.cursor/mcp.json` | Key `mcpServers`. Transports: stdio, SSE and Streamable HTTP. | https://cursor.com/docs/mcp.md |

- The exact Claude and Codex skill directories that Cursor reads for compatibility are not quoted in the sources consulted.

<details>
<summary>Details</summary>

## Renamed 2026-12-07 (ADR-021)
- Cursor became Grok Build on 2026-11-30: the product page reads "Cursor is now Grok Build", and the subagents documentation at cursor.com redirects to docs.grok.com (checked 2026-12-07). The maintainer decided on 2026-12-07 to rename the target platform; this file was `PLT-005-cursor.md`. Folder names (`.cursor/`), file formats and the evidence gathered under the Cursor name stay valid. Earlier reports, reviews and the CHANGELOG keep the name Cursor as history.

## Review 2026-12-03 (Phase 5 closure, T-114)
- Target platform of the knowledge base (ADR-005; OpenCode means OpenCode 2, ADR-012). Its Component Organization section was reviewed on 2026-11-18.


## Purpose
AI code editor for software development (Grok Build desktop app, formerly Cursor). Target platform of the knowledge base.

## Key Features
- Agent mode
- Custom subagents defined as Markdown files with YAML front matter
- Reads subagent definitions from other tools' project folders as well as its own (see Notes)

## Evaluation
Not evaluated yet.

## Architectural Role
Target platform with the same compatibility priority as the other four; it may become the primary platform (AD-5).

## Recommended Usage
Determined per component by the Platform Compatibility matrices (ADR-005).

## Related Resources
- PLT-001, PLT-002, PLT-003, PLT-004 (other target platforms)

## Notes
Documented (not tested), from https://cursor.com/docs/agent/subagents (consulted 2026-11-13): custom subagents live in `.cursor/agents/`; Cursor also reads subagent definitions from `.claude/agents/` and `.codex/agents/`. The full component organization (instruction files, skills, agents, plugins, MCP servers) is documented in the Component Organization section (2026-11-18), as required by ADR-005.

</details>
