---
id: PLG-006
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# token-weather (Claude Code mod)

## Summary
Official sample mod that draws a forecast of the context window above the prompt.

## Repository
https://github.com/anthropics/claude-code-playground — `claude-code/mods/token-weather` (reviewed at `569c528`)

## Official Documentation
https://github.com/anthropics/claude-code-playground#readme

## Category
Plugins · Claude Code interface mod · Domain: Cross-cutting

## Priority
Medium

## Purpose
Official sample mod that draws a forecast of the context window above the prompt.

## Key Features
- Band above the prompt with context usage
- Complete plugin with a README that explains how it was built

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Cursor | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

## Adapter Requirements
None on Claude Code. OpenCode equivalent: `opencode-quota` (PLG-012).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Sample shared as is, without support
- Interface: Claude Code terminal and desktop Code tab

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
OpenCode equivalent: PLG-012.

## Last Review
2026-12-02

## Notes
License: Apache 2.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
