---
id: SAG-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-014-subagents.md, docs/reviews/RPT-014-architecture-review.md, ADR-019]
---

# Superpowers Implementer

## Summary
Implements one task of a written plan test-first and reports back to the controller.

## At a Glance

| | |
|---|---|
| Category | Subagents · Workflow subagent (Superpowers) · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/obra/superpowers — `skills/subagent-driven-development/implementer-prompt.md` (reviewed at `22f0b46`) |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-001, ADR-019, ADR-020 |
| Invocation | subagent (ADR-019) |
| Model assignment | C: helper for mechanical tasks, main for integration tasks · B: build (ADR-020) |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: prompt template dispatched by the Superpowers skill to the platform's general subagent; Superpowers ships an OpenCode 2 plugin (ECO-002) | Dispatched to the `general` subagent |
| Claude Code | Native | Documented, not tested: prompt template dispatched by the Superpowers skill to the platform's general subagent; Superpowers ships a Claude Code plugin (ECO-002) | — |
| Codex CLI | Fully Compatible | Documented, not tested: prompt template dispatched by the Superpowers skill to the platform's general subagent; Superpowers ships a Codex plugin (ECO-002) | Codex delegates because the skill asks for it (RPT-014) |
| Gemini CLI | Fully Compatible | Documented, not tested: prompt template dispatched by the Superpowers skill to the platform's general subagent; Superpowers ships a Gemini CLI extension (ECO-002) | Dispatched to the `generalist` subagent; no nesting |
| Grok Build | Fully Compatible | Documented, not tested: prompt template dispatched by the Superpowers skill to the platform's general subagent; Superpowers ships a Cursor plugin (ECO-002) | — |

<details>
<summary>Details</summary>

## Key Features
- One task per subagent, fresh context
- Test-first implementation and self-review before reporting
- Part of the Superpowers workflow adopted in ADR-001 (ECO-002); recorded here so the layer is complete

## Limitations
- Not a standalone agent file: used only through the Superpowers skill
- The template asks for a model per subagent; under ADR-020 the tier of this file decides it

## Notes
License: MIT (Superpowers). Installed with Superpowers, not separately.
</details>
