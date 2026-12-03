---
id: PLG-005
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# Agent Notifications

## Summary
Desktop notifications for coding agents when they finish or need input, on macOS, Linux and Windows.

## Repository
https://github.com/777genius/agent-notifications (reviewed at `8bd295d`)

## Official Documentation
https://github.com/777genius/agent-notifications#readme

## Category
Plugins · Cross-environment notifications · Domain: Cross-cutting

## Priority
Low

## Purpose
Desktop notifications for coding agents when they finish or need input, on macOS, Linux and Windows.

## Key Features
- Supports Claude Code, Codex CLI, OpenCode, Gemini CLI, Cursor CLI, Qoder and Pi
- Installer that lets you choose the agents to configure

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: one plugin for OpenCode 1 and OpenCode 2 (README; `docs/opencode-notifications.md`; ADR-012) | — |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README) | — |
| Cursor | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README) | — |

## Adapter Requirements
Installed with the source's installer for each selected agent.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- GPL-3.0: modified copies that are redistributed must stay GPL; using it unchanged has no such obligation (maintainer decision of 2026-12-02)
- The OpenCode guide targets OpenCode 1

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
—

## Last Review
2026-12-03

## Notes
License: GPL-3.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
