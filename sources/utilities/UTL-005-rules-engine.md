---
id: UTL-005
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: ["https://github.com/affaan-m/everything-claude-code (rules/ at 4adeee6)", research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# ECC Rules Engine

## Summary
ECC's Markdown rules: a common layer (coding style, git workflow, testing, security, hooks, agents, performance) and one folder per language.

## At a Glance

| | |
|---|---|
| Category | Utilities · Rules · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/affaan-m/everything-claude-code — `rules/` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/everything-claude-code/tree/main/rules |
| Related ADRs | ADR-002 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: `instructions` list in ECC's `.opencode/opencode.json`; OpenCode 2 not checked by the source | Rules as instructions |
| Claude Code | Native | Documented, not tested: `~/.claude/rules` (rules/README.md) | — |
| Codex CLI | Adaptable | Documented, not tested: ECC's `.codex/AGENTS.md` | Rules as AGENTS.md |
| Gemini CLI | Adaptable | Documented, not tested: ECC's `.gemini/GEMINI.md` | Rules as GEMINI.md |
| Grok Build | Fully Compatible | Documented, not tested: `.cursor/rules` in ECC | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- Source recorded: ECC `rules/` (closes this file's part of T-114); kind changed from conceptual pattern to component.
- Selective (ADR-002): the common layer plus the languages of the project's domains. ECC turns off the Claude co-author trailer by default, in line with the repository's commit rules.
- Ratings declared before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.

## Earlier Content (recorded before the review)

## Purpose
Enforce system-wide rules across all agents and workflows.

## Key Features
- Rule enforcement
- Policy validation
- Execution constraints
- Security layer

## Notes
Core ECC governance system.

</details>
