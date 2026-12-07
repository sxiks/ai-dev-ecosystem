---
id: SAG-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Type Design Analyzer

## Summary
Rates the design of new or changed types: encapsulation, invariants and how well they are enforced.

## At a Glance

| | |
|---|---|
| Category | Subagents · Review · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/pr-review-toolkit/agents/type-design-analyzer.md` (reviewed at `47b2221`) |
| Documentation | https://github.com/anthropics/claude-plugins-official |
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
- Specialized pass that complements AGT-011 Code Reviewer and the Superpowers reviewers

## Limitations
- No `tools` field upstream: read-only access is added by the adapter (ADR-019)

## Notes
License: Apache-2.0 (pr-review-toolkit). ECC has a shorter MIT rewrite with the same name.
</details>
