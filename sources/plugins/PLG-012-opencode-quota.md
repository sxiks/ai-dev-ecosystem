---
id: PLG-012
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# OpenCode Quota

## Summary
Quota toasts and token tracking for OpenCode sessions.

## Repository
https://github.com/slkiser/opencode-quota (reviewed at `7af4a67`)

## Official Documentation
https://github.com/slkiser/opencode-quota#readme

## Category
Plugins · OpenCode plugin · Domain: Cross-cutting

## Priority
Low

## Purpose
Quota toasts and token tracking for OpenCode sessions.

## Key Features
- Quota and token usage notifications
- Provider usage tracking

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: OpenCode plugin; version 5 targets OpenCode 2 (README; ADR-012) | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Cursor | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

## Adapter Requirements
None on OpenCode. Claude Code equivalent: `token-weather` (PLG-006).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Version 5 or later is required on OpenCode 2; version 4 is the OpenCode 1 line (README)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
Claude Code equivalent: PLG-006.

## Last Review
2026-12-03

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
