---
id: PLG-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# OpenCode Dir Tree TUI

## Summary
File tree sidebar for the OpenCode terminal with Git changes and quick file actions.

## Repository
https://github.com/aihaipeng/opencode-dir-tree-tui (reviewed at `883cff4`)

## Official Documentation
https://github.com/aihaipeng/opencode-dir-tree-tui#readme

## Category
Plugins · OpenCode interface plugin · Domain: Cross-cutting

## Priority
Low

## Purpose
File tree sidebar for the OpenCode terminal with Git changes and quick file actions.

## Key Features
- Sidebar with files and Git changes
- Copy paths, open files and folders

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: OpenCode 2 terminal plugin (README; ADR-012) | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Cursor | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

## Adapter Requirements
None on OpenCode. Claude Code equivalent: Filetree (PLG-010).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Requires OpenCode 2.0 or later; terminal UI only (version 0.5.1 is the OpenCode 1 line and is not used, ADR-012)
- No commits since 2026-10-11

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
Claude Code equivalent: PLG-010.

## Last Review
2026-12-03

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
