---
id: LSP-005
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# Dart analysis server

## Summary
The Dart SDK's analyzer as a language server (`dart language-server`) and as the `dart analyze` and `flutter analyze` commands.

## At a Glance

| | |
|---|---|
| Category | Language servers · Dart and Flutter · Domain: Mobile |
| Priority | Low |
| Repository | https://github.com/dart-lang/sdk (reviewed at `89697b0`) |
| Documentation | https://dart.dev/tools/analysis |
| Related ADRs | ADR-015 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenCode 2 runs no language servers (ADR-012); the agent runs `dart analyze` or `flutter analyze` instead (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Fully Compatible | Documented, not tested: `dart-analyzer` plugin of PLG-024 or a plugin `lspServers` entry | — |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `dart analyze` or `flutter analyze` (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs `dart analyze` or `flutter analyze` (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: Cursor is built on VS Code; language support through the Dart extension | — |

<details>
<summary>Details</summary>

## Key Features
- Diagnostics, fixes and navigation for `.dart`

## Limitations
- Needs the Dart or Flutter SDK

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-036 (dart-flutter-patterns), PLG-024.

## Notes
License: BSD-3-Clause.
</details>
