---
id: PLG-018
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Hookify (official plugin)

## Summary
Creates hooks that prevent unwanted behaviors by analyzing conversation patterns.

## Repository
https://github.com/anthropics/claude-plugins-official — `plugins/hookify` (reviewed at `e599fbc`)

## Official Documentation
https://github.com/anthropics/claude-plugins-official#readme

## Category
Plugins · Claude Code plugin · Domain: Cross-cutting

## Priority
Medium

## Purpose
Creates hooks that prevent unwanted behaviors by analyzing conversation patterns.

## Key Features
- Commands and an agent to create hooks from patterns
- Matchers and examples

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | — | — |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
None on Claude Code. Hooks it creates can be ported by hand to Codex, Cursor and Gemini CLI hooks.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Generated hooks must be reviewed before use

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
