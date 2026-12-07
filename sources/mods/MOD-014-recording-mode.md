---
id: MOD-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# Recording Mode (Claude Code mod)

## Summary
Masks keys, personal details and business figures on screen and keeps private files closed while recording.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/nateherkai/claude-code-mods — `recording-mode` (reviewed at `33a936f`) |
| Documentation | https://github.com/nateherkai/claude-code-mods#recording-mode |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- `/rec`, `/rec strict`, `/rec off`, `/rec config`
- Masks secrets, `.env` values, contact details and figures; keeps credential and finance files closed
- Red REC marker above the prompt

## Limitations
- Changes what is drawn and what Claude may open, not what is stored
- Desktop sidebar chat titles cannot be masked
- Needs Claude Code 2.1.287 or later

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-013 (secret-guard).

## Notes
License: MIT. No OpenCode equivalent found (gap). Data stays under `~/.claude/mods-data/`.
</details>
