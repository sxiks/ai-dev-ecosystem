---
id: PLG-014
kind: component
research_status: reviewed
decision: rejected
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# OpenCode Light Themes

## Summary
Curated collection of 21 light color themes for OpenCode.

## Repository
https://github.com/fatihtoprakk/opencode-light-themes (reviewed at `b6e2f18`)

## Official Documentation
https://github.com/fatihtoprakk/opencode-light-themes#readme

## Category
Plugins · OpenCode themes · Domain: Cross-cutting

## Priority
Low

## Purpose
Curated collection of 21 light color themes for OpenCode.

## Key Features
- 21 light themes in OpenCode's theme format

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | The themes use the OpenCode 1 format (`defs`, `theme`); the OpenCode 2 themes documentation does not say whether that format loads (ADR-012) | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Cursor | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

## Adapter Requirements
Theme files copied to OpenCode's themes location. Claude Code equivalent: Theme Examples (PLG-011).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011); rejected by ADR-012

## Limitations
- Light themes only; OpenCode ships its own themes as well
- OpenCode 1 theme format; OpenCode 2 themes use a `base` token tree and hue palettes

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
Claude Code equivalent: PLG-011.

## Last Review
2026-12-03

## Notes
Rejected on 2026-12-03 by the maintainer's decision (ADR-012): OpenCode 2 native themes are used instead, and a custom theme, if needed, is generated in the OpenCode 2 format with the theme tool. License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
