---
id: PLG-003
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# CC Safety Net

## Summary
Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs.

## Repository
https://github.com/kenryu42/claude-code-safety-net (reviewed at `dca2a22`)

## Official Documentation
https://github.com/kenryu42/claude-code-safety-net#readme

## Category
Plugins · Cross-environment guard · Domain: Cybersecurity

## Priority
High

## Purpose
Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs.

## Key Features
- Parses what a command does before it runs
- Blocks destructive commands and secret access
- Installation guides per coding CLI

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the source lists OpenCode as supported (README, Supported coding CLIs; also GitHub Copilot CLI) and ships an OpenCode 2 host (`src/hosts/opencode/v2.ts`; ADR-012) | — |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Cursor | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |

## Adapter Requirements
Installed per platform with the source's own installation guide; on OpenCode as a plugin, elsewhere as hooks.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- The README carries sponsor links to model relay services, unrelated to the tool

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
Replaces the need for a per-platform guard; complements the `blast-radius` mod on Claude Code.

## Last Review
2026-12-03

## Notes
License: MIT. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
