---
id: PLG-009
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Flightdeck (Claude Code mod)

## Summary
Live dashboard of context, cost, permission checks and subagents, without changing tool calls.

## Repository
https://github.com/scasella/claude-flightdeck (reviewed at `626cc0b`)

## Official Documentation
https://github.com/scasella/claude-flightdeck#readme

## Category
Plugins · Claude Code interface mod · Domain: Cross-cutting

## Priority
Low

## Purpose
Live dashboard of context, cost, permission checks and subagents, without changing tool calls.

## Key Features
- Pane with context, cost, permissions and subagents
- Read-only by design (catalog reach level 1)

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
None on Claude Code. No equivalent on other platforms.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- No mature OpenCode equivalent found (gap recorded in RPT-004)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
—

## Last Review
2026-12-02

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
