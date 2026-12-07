---
id: SAG-020
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# UI Visual Validator

## Summary
Checks UI changes against the intended design from screenshots and reports visual regressions.

## At a Glance

| | |
|---|---|
| Category | Subagents · Review · Domain: Frontend; UI/UX design |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/accessibility-compliance/agents/ui-visual-validator.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents |
| Related ADRs | ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with `mode: subagent` (PLT-001, RPT-014) | `tools` mapped to `permissions`; `color` dropped |
| Claude Code | Native | Documented, not tested: written in the Claude Code subagent format (`agents/*.md`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Tool allowlist not carried over; read-only expressed as `sandbox_mode = "read-only"`; runs only when delegation is asked for |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/`, front matter mapped to Gemini CLI fields (PLT-004, RPT-014) | Claude Code tool names mapped to Gemini CLI tools; no nested subagents |
| Grok Build | Adaptable | Documented, not tested: reads `.claude/agents/` and `.cursor/agents/` (PLT-005, RPT-014) | `tools` not honored; read-only expressed as `readonly: true` |

<details>
<summary>Details</summary>

## Key Features
- Visual verification of a change

## Limitations
- Needs screenshots, for example from Playwright (MCP) or Obscura (MCP-030)

## Notes
License: MIT.
</details>
