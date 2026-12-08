---
id: SAG-006
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Code Explorer

## Summary
Traces how an existing feature works through the codebase and reports entry points, flow and dependencies.

## At a Glance

| | |
|---|---|
| Category | Subagents · Exploration · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/feature-dev/agents/code-explorer.md` (reviewed at `47b2221`) |
| Documentation | https://github.com/anthropics/claude-plugins-official |
| Related ADRs | ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: helper · B: search (ADR-020) |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Tested on GPU workstation profile, 2026-12-08: OpenCode 2.4.5, file rendered by `scripts/render_agents.py` into `~/.config/opencode/agents/` (`mode: subagent`, helper model) — explained a file correctly; asked to create a file, it could not (no file was written), although the main agent then reported the file as created | `tools` mapped to `permissions` (deny everything, then allow the source's tools); `color` dropped |
| Claude Code | Native | Tested on GPU workstation profile, 2026-12-08: Claude Code 2.1.340, file rendered by `scripts/render_agents.py` into `~/.claude/agents/` (model `haiku`) — explained a file correctly in the background; asked to create a file, it could not and said so | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Tool allowlist not carried over; read-only expressed as `sandbox_mode = "read-only"`; runs only when delegation is asked for |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/`, front matter mapped to Gemini CLI fields (PLT-004, RPT-014) | Claude Code tool names mapped to Gemini CLI tools; no nested subagents |
| Grok Build | Adaptable | Documented, not tested: reads `.claude/agents/` and `.cursor/agents/` (PLT-005, RPT-014) | `tools` not honored; read-only expressed as `readonly: true` |

<details>
<summary>Details</summary>

## Key Features
- Read-only tools (search, read, web)
- Report with file references

## Limitations
- Written for the feature-dev plugin; used here as a standalone file

## Notes
License: Apache-2.0 (plugin LICENSE). Alternative: ECC rewrite `agents/code-explorer.md` (MIT).
</details>
