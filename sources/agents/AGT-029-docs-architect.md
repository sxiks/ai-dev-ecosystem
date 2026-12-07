---
id: AGT-029
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# Docs Architect (wshobson)

## Summary
Creates long-form technical documentation from an existing codebase: architecture, design patterns and implementation details.

## At a Glance

| | |
|---|---|
| Category | Agents · Documentation · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/documentation-generation/agents/docs-architect.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents/tree/main/plugins/documentation-generation |
| Related ADRs | ADR-008 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: docs (ADR-020) |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with OpenCode 2 fields (PLT-001) | Tool allowlist mapped to `permissions` |
| Claude Code | Native | Documented, not tested: Claude Code agent format of the source | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a TOML agent in `.codex/agents/` (PLT-003) | Tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/` (PLT-004) | Tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Key Features
- Long-form manuals from code

## Limitations
- Writes files: changes go through review

## Notes
License: MIT.
</details>
