---
id: PLG-010
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Filetree (Claude Code mod)

## Summary
File tree with Git status that highlights files as Claude reads or edits them; selecting a file passes its path to Claude.

## Repository
https://github.com/data-goblin/claude-code-filetree (reviewed at `ed9ef59`)

## Official Documentation
https://github.com/data-goblin/claude-code-filetree#readme

## Category
Plugins · Claude Code interface mod · Domain: Cross-cutting

## Priority
Low

## Purpose
File tree with Git status that highlights files as Claude reads or edits them; selecting a file passes its path to Claude.

## Key Features
- Pane with the file tree and Git status
- Highlights files Claude reads or edits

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
None on Claude Code. OpenCode equivalent: `opencode-dir-tree-tui` (PLG-013).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Broad access according to the catalog scan (runs processes, writes files, changes configuration, writes the clipboard): review before installing

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
OpenCode equivalent: PLG-013.

## Last Review
2026-12-02

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
