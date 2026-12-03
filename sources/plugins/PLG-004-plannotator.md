---
id: PLG-004
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012]
---

# Plannotator

## Summary
Local, browser-based review surface for plans and code from coding agents, with replies sent back to the agent.

## Repository
https://github.com/backnotprop/plannotator (reviewed at `8c3193a`)

## Official Documentation
https://github.com/backnotprop/plannotator#readme

## Category
Plugins · Cross-environment review interface · Domain: Cross-cutting

## Priority
Medium

## Purpose
Local, browser-based review surface for plans and code from coding agents, with replies sent back to the agent.

## Key Features
- Plan and code review with annotations in the browser
- Plugins for Claude Code, OpenCode and Pi; hooks for Codex and Gemini CLI
- Slash commands, or `$plannotator-*` skills on Codex

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the source documents OpenCode 2 with the `plugins` key (`apps/opencode-plugin/README.md`, OpenCode 2; ADR-012) | Plan and code review and slash commands preserved; no toast or session URL on OpenCode 2 |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README, Install) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README, Install) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README, Install) | — |
| Cursor | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README, Install) | — |

## Adapter Requirements
Installed with the source's installer; on OpenCode, added to the plugin list of the configuration.

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- The installer downloads a binary from GitHub Releases and can contact npm
- On OpenCode 2 the plugin shows no toast or session URL (`apps/opencode-plugin/README.md`)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011, ADR-012

## Related Resources
Network at install time only, per its README.

## Last Review
2026-12-03

## Notes
License: MIT or Apache 2.0 (dual). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
