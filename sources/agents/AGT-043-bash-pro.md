---
id: AGT-043
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Bash Pro (wshobson)

## Summary
Writes and reviews defensive Bash scripts: strict mode, quoting, ShellCheck and tests.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/shell-scripting/agents/bash-pro.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents |
| Related ADRs | ADR-008, ADR-019, ADR-020 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: build (ADR-020) |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with `mode: subagent` (PLT-001, RPT-014) | `tools` mapped to `permissions`; `color` dropped |
| Claude Code | Native | Documented, not tested: written in the Claude Code subagent format (`agents/*.md`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Tool allowlist not carried over; read-only expressed as `sandbox_mode = "read-only"`; runs only when delegation is asked for |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/`, front matter mapped to Gemini CLI fields (PLT-004, RPT-014) | Claude Code tool names mapped to Gemini CLI tools; no nested subagents |
| Grok Build | Adaptable | Documented, not tested: reads `.claude/agents/` and `.cursor/agents/` (PLT-005, RPT-014) | `tools` not honored |

<details>
<summary>Details</summary>

## Key Features
- ShellCheck and Bats practices

## Limitations
- Bash only; posix-shell-pro is the POSIX sh variant (reference)

## Notes
License: MIT. Used for the repository scripts (T-132).
</details>
