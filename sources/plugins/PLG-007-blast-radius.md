---
id: PLG-007
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# blast-radius (Claude Code mod)

## Summary
Official sample mod that holds a risky shell command, such as `rm -rf` or a force push, shows what it would change and asks to proceed or cancel.

## Repository
https://github.com/anthropics/claude-code-playground — `claude-code/mods/blast-radius` (reviewed at `569c528`)

## Official Documentation
https://github.com/anthropics/claude-code-playground#readme

## Category
Plugins · Claude Code interface mod · Domain: Cybersecurity

## Priority
Medium

## Purpose
Official sample mod that holds a risky shell command, such as `rm -rf` or a force push, shows what it would change and asks to proceed or cancel.

## Key Features
- Holds risky commands before they run
- Shows the expected change with buttons to proceed or cancel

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
None on Claude Code. On other platforms the guard part is covered by CC Safety Net (PLG-003), without the preview.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Sample shared as is, without support
- Runs processes to preview changes

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
Cross-environment guard: PLG-003.

## Last Review
2026-12-02

## Notes
License: Apache 2.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
