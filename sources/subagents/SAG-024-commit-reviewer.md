---
id: SAG-024
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Commit Reviewer

## Summary
Drafts or checks a Conventional Commits message from the staged diff and the repository's history.

## At a Glance

| | |
|---|---|
| Category | Subagents · Git · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/affaan-m/everything-claude-code — `agents/commit-reviewer.md` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/everything-claude-code |
| Related ADRs | ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: helper · B: docs (ADR-020) |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: rendered by `scripts/render_agents.py` into `~/.config/opencode/agents/` with `mode: subagent` and the helper model (pilot of 2026-12-08, not run) | `tools` mapped to `permissions` (deny everything, then allow the source's tools); `color` dropped; shell on `ask` |
| Claude Code | Native | Documented, not tested: rendered by `scripts/render_agents.py` into `~/.claude/agents/` with model `haiku` (pilot of 2026-12-08, not run) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Tool allowlist not carried over; read-only expressed as `sandbox_mode = "read-only"`; runs only when delegation is asked for |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/`, front matter mapped to Gemini CLI fields (PLT-004, RPT-014) | Claude Code tool names mapped to Gemini CLI tools; no nested subagents |
| Grok Build | Adaptable | Documented, not tested: reads `.claude/agents/` and `.cursor/agents/` (PLT-005, RPT-014) | `tools` not honored; read-only expressed as `readonly: true` |

<details>
<summary>Details</summary>

## Key Features
- Never runs `git commit`
- Flags diffs that should be split

## Limitations
- The repository's commit-msg hook stays the gate: no AI attribution lines

## Notes
License: MIT (ECC, ADR-002).
</details>
