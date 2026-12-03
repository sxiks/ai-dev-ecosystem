---
id: PLG-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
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
| OpenCode | Native | Documented, not tested: OpenCode plugin | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Cursor | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

## Adapter Requirements
Theme files copied to OpenCode's themes location. Claude Code equivalent: Theme Examples (PLG-011).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Light themes only; OpenCode ships its own themes as well

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
Claude Code equivalent: PLG-011.

## Last Review
2026-12-02

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
