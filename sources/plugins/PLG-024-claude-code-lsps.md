---
id: PLG-024
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# Claude Code LSPs (boostvolt)

## Summary
Community collection of Claude Code plugins that connect 25 language servers.

## At a Glance

| | |
|---|---|
| Category | Plugins · Claude Code language servers · Domain: DevOps and infrastructure; Mobile |
| Priority | Low |
| Repository | https://github.com/boostvolt/claude-code-lsps (reviewed at `351b4e0`) |
| Documentation | https://github.com/boostvolt/claude-code-lsps#readme |
| Related ADRs | ADR-011, ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | Other platforms: command-line checks (ADR-015) |
| Claude Code | Native | Documented, not tested: Claude Code plugin marketplace with `.lsp.json` per plugin (README) | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | Other platforms: command-line checks (ADR-015) |
| Gemini CLI | Platform-Specific | Claude Code plugin format | Other platforms: command-line checks (ADR-015) |
| Grok Build | Platform-Specific | Claude Code plugin format | Other platforms: command-line checks (ADR-015) |

<details>
<summary>Details</summary>

## Key Features
- Plugins with `.lsp.json` and a check hook

## Limitations
- Community maintained
- Only four plugins are used

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
LSP-003, LSP-004, LSP-005.

## Notes
License: MIT. Selective: `bash-language-server`, `yaml-language-server`, `dart-analyzer` and `terraform-ls`, which have no official plugin.
</details>
