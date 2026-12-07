---
id: LSP-003
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# bash-language-server

## Summary
Language server for Bash and shell scripts; reports ShellCheck findings when ShellCheck is installed.

## At a Glance

| | |
|---|---|
| Category | Language servers · Shell · Domain: DevOps and infrastructure |
| Priority | Low |
| Repository | https://github.com/bash-lsp/bash-language-server (reviewed at `97f19d2`) |
| Documentation | https://github.com/bash-lsp/bash-language-server#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenCode 2 runs no language servers (ADR-012); the agent runs `shellcheck` instead (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Fully Compatible | Documented, not tested: `bash-language-server` plugin of PLG-024 or a plugin `lspServers` entry | — |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `shellcheck` (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `shellcheck` (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: Cursor is built on VS Code; language support through the Bash IDE extension | — |

<details>
<summary>Details</summary>

## Key Features
- Diagnostics, completion and navigation for `.sh` and `.bash`

## Limitations
- No official Claude Code plugin

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
UTL-012 (ShellCheck), PLG-024.

## Notes
License: MIT.
</details>
