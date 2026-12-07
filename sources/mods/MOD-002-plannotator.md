---
id: MOD-002
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# Plannotator

## Summary
Local, browser-based review surface for plans and code from coding agents, with replies sent back to the agent.

## At a Glance

| | |
|---|---|
| Category | Mods · Cross-environment review interface · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/backnotprop/plannotator (reviewed at `8c3193a`) |
| Documentation | https://github.com/backnotprop/plannotator#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the source documents OpenCode 2 with the `plugins` key (`apps/opencode-plugin/README.md`, OpenCode 2; ADR-012) | Plan and code review and slash commands preserved; no toast or session URL on OpenCode 2 |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README, Install) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README, Install) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README, Install) | — |
| Grok Build | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README, Install) | — |

<details>
<summary>Details</summary>

## Key Features
- Plan and code review with annotations in the browser
- Plugins for Claude Code, OpenCode and Pi; hooks for Codex and Gemini CLI
- Slash commands, or `$plannotator-*` skills on Codex

## Adapter Requirements
Installed with the source's installer; on OpenCode, added to the plugin list of the configuration.

## Limitations
- The installer downloads a binary from GitHub Releases and can contact npm
- On OpenCode 2 the plugin shows no toast or session URL (`apps/opencode-plugin/README.md`)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Network at install time only, per its README.

## Notes
License: MIT or Apache 2.0 (dual).

</details>
