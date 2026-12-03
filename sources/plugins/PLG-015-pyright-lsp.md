---
id: PLG-015
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Pyright LSP (official plugin)

## Summary
Python language server (Pyright) for type checking and code intelligence in Claude Code.

## Repository
https://github.com/anthropics/claude-plugins-official — `plugins/pyright-lsp` (reviewed at `e599fbc`)

## Official Documentation
https://github.com/anthropics/claude-plugins-official#readme

## Category
Plugins · Claude Code plugin · Domain: Backend

## Priority
High

## Purpose
Python language server (Pyright) for type checking and code intelligence in Claude Code.

## Key Features
- Type checking and code intelligence for Python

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
- Needs Pyright installed
- Other platforms configure language servers in their own way (OpenCode 2 keeps the LSP configuration but runs no language servers, per the setup notes)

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
