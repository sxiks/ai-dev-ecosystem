---
id: MOD-021
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# Cache Keeper (Claude Code mod)

## Summary
Shows whether a chat's prompt cache is warm, what a cold restart would cost, keeps big chats warm and hands a chat off to a fresh one.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/nateherkai/claude-code-mods — `cache-keeper` (reviewed at `33a936f`) |
| Documentation | https://github.com/nateherkai/claude-code-mods#cache-keeper |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | OpenCode equivalent: `opencode-cache-stats` (cache hit rate; listed in awesome-opencode, not reviewed) |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Cache status line, `/keepwarm`, cold-send guard, `/board`, `/handoff`

## Limitations
- Keep-warm pings are model requests with a cost

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-029 (cache-clock), MOD-004 (token-weather).

## Notes
License: MIT. Reference: its keep-warm pings spend tokens; MOD-004 and MOD-018 cover the readings.
</details>
