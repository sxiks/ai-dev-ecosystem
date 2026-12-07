---
id: LSP-002
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# typescript-language-server

## Summary
Language server for TypeScript and JavaScript built on the TypeScript compiler; `tsc --noEmit` gives the same type errors from the command line.

## At a Glance

| | |
|---|---|
| Category | Language servers · TypeScript and JavaScript · Domain: Frontend; UI/UX design; Mobile |
| Priority | Medium |
| Repository | https://github.com/typescript-language-server/typescript-language-server (reviewed at `bd67fe3`); TypeScript `microsoft/TypeScript` (reviewed at `db0cce3`) |
| Documentation | https://github.com/typescript-language-server/typescript-language-server#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenCode 2 runs no language servers (ADR-012); the agent runs `tsc --noEmit` instead (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Native | Documented, not tested: official plugin `typescript-lsp` (PLG-016) | — |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `tsc --noEmit` (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `tsc --noEmit` (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: Cursor is built on VS Code; language support through the built-in TypeScript extension | — |

<details>
<summary>Details</summary>

## Key Features
- Diagnostics and navigation for `.ts`, `.tsx`, `.js`, `.jsx`
- `tsc --noEmit` for non-interactive checks

## Limitations
- Needs the project's TypeScript version

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
PLG-016, UTL-010 (ESLint).

## Notes
License: MIT (server); Apache-2.0 (TypeScript).
</details>
