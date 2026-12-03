---
id: PLG-017
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Security Guidance (official plugin)

## Summary
Security review of generated code: pattern-based warnings on edits, model review of the diff when Claude stops, and a commit reviewer.

## Repository
https://github.com/anthropics/claude-plugins-official — `plugins/security-guidance` (reviewed at `e599fbc`)

## Official Documentation
https://github.com/anthropics/claude-plugins-official#readme

## Category
Plugins · Claude Code plugin · Domain: Cybersecurity

## Priority
High

## Purpose
Security review of generated code: pattern-based warnings on edits, model review of the diff when Claude stops, and a commit reviewer.

## Key Features
- Warnings on edits
- Diff review on Stop
- Commit reviewer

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
None on Claude Code.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Uses hooks; the diff review calls the model and spends usage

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
