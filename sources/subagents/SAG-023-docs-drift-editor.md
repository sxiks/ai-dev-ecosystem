---
id: SAG-023
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Docs Drift Editor

## Summary
Updates Markdown pages that drifted from a code change with minimal edits, never inventing commands, URLs or versions.

## At a Glance

| | |
|---|---|
| Category | Subagents · Documentation · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/VoltAgent/awesome-claude-code-subagents — `categories/06-developer-experience/docs-drift-editor.md` (reviewed at `ed74d11`) |
| Documentation | https://github.com/VoltAgent/awesome-claude-code-subagents |
| Related ADRs | ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: helper · B: docs (ADR-020) |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with `mode: subagent` (PLT-001, RPT-014) | `tools` mapped to `permissions`; `color` dropped |
| Claude Code | Native | Documented, not tested: written in the Claude Code subagent format (`agents/*.md`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Tool allowlist not carried over; runs only when delegation is asked for |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/`, front matter mapped to Gemini CLI fields (PLT-004, RPT-014) | Claude Code tool names mapped to Gemini CLI tools; no nested subagents |
| Grok Build | Adaptable | Documented, not tested: reads `.claude/agents/` and `.cursor/agents/` (PLT-005, RPT-014) | `tools` not honored |

<details>
<summary>Details</summary>

## Key Features
- Edits only the pages it is given
- Skips and leaves a TODO when the edit would rewrite more than about 40% of a page
- JSON report of edited and skipped pages

## Limitations
- Expects the diff and the list of drifted pages as input
- AGT-031 Doc Updater covers broader documentation updates

## Notes
License: MIT. Hand-written, unlike most VoltAgent agents.
</details>
