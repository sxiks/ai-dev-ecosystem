---
id: MOD-010
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# OpenCode Quota

## Summary
Quota toasts and token tracking for OpenCode sessions.

## At a Glance

| | |
|---|---|
| Category | Mods · OpenCode plugin · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/slkiser/opencode-quota (reviewed at `7af4a67`) |
| Documentation | https://github.com/slkiser/opencode-quota#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: OpenCode plugin; version 5 targets OpenCode 2 (README; ADR-012) | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Quota and token usage notifications
- Provider usage tracking

## Adapter Requirements
None on OpenCode. Claude Code equivalent: `token-weather` (MOD-004).

## Limitations
- Version 5 or later is required on OpenCode 2; version 4 is the OpenCode 1 line (README)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Claude Code equivalent: MOD-004.

## Notes
License: MIT.

</details>
