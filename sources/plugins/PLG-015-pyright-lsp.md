---
id: PLG-015
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Pyright LSP (official plugin)

## Summary
Python language server (Pyright) for type checking and code intelligence in Claude Code.

## At a Glance

| | |
|---|---|
| Category | Plugins · Claude Code plugin · Domain: Backend |
| Priority | High |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/pyright-lsp` (reviewed at `e599fbc`) |
| Documentation | https://github.com/anthropics/claude-plugins-official#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | Command-line checks `ruff check` and `pyright` (ADR-015) |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | Command-line checks `ruff check` and `pyright` (ADR-015) |
| Gemini CLI | Platform-Specific | Claude Code plugin format | Command-line checks `ruff check` and `pyright` (ADR-015) |
| Grok Build | Platform-Specific | Claude Code plugin format | Cursor language extensions (ADR-015) |

<details>
<summary>Details</summary>

## Key Features
- Type checking and code intelligence for Python

## Adapter Requirements
None on Claude Code.

## Limitations
- Needs Pyright installed
- Other platforms configure language servers in their own way (OpenCode 2 keeps the LSP configuration but runs no language servers, per the setup notes)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
