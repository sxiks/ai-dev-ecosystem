---
id: PLG-011
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Theme Examples (Claude Code desktop)

## Summary
Official plugin with thirty-eight scenes to paint behind the Claude Code desktop window, light and dark.

## Repository
https://github.com/anthropics/claude-plugins-official — `plugins/theme-examples` (reviewed at `e599fbc`)

## Official Documentation
https://github.com/anthropics/claude-plugins-official#readme

## Category
Plugins · Claude Code interface mod · Domain: Cross-cutting

## Priority
Low

## Purpose
Official plugin with thirty-eight scenes to paint behind the Claude Code desktop window, light and dark.

## Key Features
- Backdrops for the desktop window, matching light and dark mode
- Example code for writing new themes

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
None on Claude Code. OpenCode uses its native OpenCode 2 themes (PLG-014 rejected, ADR-012).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Desktop app only (window backdrop)
- A theme is executable mod code with the same access as other mods

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
OpenCode equivalent: OpenCode 2 native themes (PLT-001, Themes); PLG-014 rejected by ADR-012.

## Last Review
2026-12-02

## Notes
License: Apache 2.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
