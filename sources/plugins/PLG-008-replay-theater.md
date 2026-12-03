---
id: PLG-008
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# replay-theater (Claude Code mod)

## Summary
Official sample mod that adds a `/replay` command to step through the file edits Claude made in the last turn.

## Repository
https://github.com/anthropics/claude-code-playground — `claude-code/mods/replay-theater` (reviewed at `569c528`)

## Official Documentation
https://github.com/anthropics/claude-code-playground#readme

## Category
Plugins · Claude Code interface mod · Domain: Cross-cutting

## Priority
Low

## Purpose
Official sample mod that adds a `/replay` command to step through the file edits Claude made in the last turn.

## Key Features
- `/replay` command with a pane to step through edits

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
- Sample shared as is, without support
- No OpenCode equivalent found (gap recorded in RPT-004)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
—

## Last Review
2026-12-02

## Notes
License: Apache 2.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
