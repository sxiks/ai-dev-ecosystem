---
id: SAG-016
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Code Simplifier

## Summary
Simplifies recently changed code for clarity and consistency without changing behavior.

## At a Glance

| | |
|---|---|
| Category | Subagents · Refactoring · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/code-simplifier/agents/code-simplifier.md` (reviewed at `47b2221`) |
| Documentation | https://github.com/anthropics/claude-plugins-official |
| Related ADRs | ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: main · B: build (ADR-020) |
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
- Works on recently modified code unless told otherwise

## Limitations
- Edits files; run tests afterwards

## Notes
License: Apache-2.0. Chosen over iannuttall `code-refactorer` and the pr-review-toolkit copy.
</details>
