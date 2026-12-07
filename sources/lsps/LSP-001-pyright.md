---
id: LSP-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# Pyright

## Summary
Python type checker and language server; the same engine runs as a language server and as the `pyright` command.

## At a Glance

| | |
|---|---|
| Category | Language servers · Python · Domain: Backend; AI engineering; Machine learning; Data analysis |
| Priority | Medium |
| Repository | https://github.com/microsoft/pyright (reviewed at `0806db9`) |
| Documentation | https://microsoft.github.io/pyright |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenCode 2 runs no language servers (ADR-012); the agent runs `pyright` instead (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Native | Documented, not tested: official plugin `pyright-lsp` (PLG-015) | — |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `pyright` (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `pyright` (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: Cursor is built on VS Code; language support through the Python extension | — |

<details>
<summary>Details</summary>

## Key Features
- Type checking, diagnostics and navigation
- `pyright` command for non-interactive checks

## Limitations
- Needs Node.js

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
PLG-015, UTL-009 (Ruff).

## Notes
License: MIT.
</details>
