---
id: LSP-004
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# yaml-language-server

## Summary
Language server for YAML with JSON Schema validation, used for CI workflows, Compose files and Kubernetes manifests.

## At a Glance

| | |
|---|---|
| Category | Language servers · YAML · Domain: DevOps and infrastructure |
| Priority | Low |
| Repository | https://github.com/redhat-developer/yaml-language-server (reviewed at `bf8ebb5`) |
| Documentation | https://github.com/redhat-developer/yaml-language-server#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenCode 2 runs no language servers (ADR-012); the agent runs `yamllint` and `actionlint` instead (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Fully Compatible | Documented, not tested: `yaml-language-server` plugin of PLG-024 or a plugin `lspServers` entry | — |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `yamllint` and `actionlint` (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `yamllint` and `actionlint` (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: Cursor is built on VS Code; language support through the YAML extension | — |

<details>
<summary>Details</summary>

## Key Features
- Schema validation and completion

## Limitations
- No official Claude Code plugin

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
UTL-014 (actionlint), UTL-015 (yamllint), PLG-024.

## Notes
License: MIT.
</details>
