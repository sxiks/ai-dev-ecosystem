---
id: AGT-020
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-009]
---

# TypeScript Reviewer (ECC)

## Summary
JavaScript and TypeScript review agent: type safety, async correctness, Node and web security, idiomatic patterns.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Frontend |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `agents/typescript-reviewer.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-008, ADR-009 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with OpenCode 2 fields (PLT-001, ADR-012); the source's OpenCode package does not include this agent | Prompt carried over; tool allowlist mapped to `permissions` |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (PLT-003) | Prompt carried over; tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Purpose
Review JavaScript and TypeScript changes.

## Key Features
- Establishes the review scope from the PR base or the local diff
- Waits for green CI and a mergeable state before reviewing a PR
- Priorities: security, type safety, async correctness, error handling, Node.js and React specifics
- Diagnostic commands and approval criteria

## Adapter Requirements
None for the platforms marked Adaptable.

## Limitations
- Uses `gh` for PR metadata when available

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related Resources
AGT-019, AGT-011

## Notes
License: MIT.

</details>
