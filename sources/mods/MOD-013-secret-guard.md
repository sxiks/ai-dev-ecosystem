---
id: MOD-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# secret-guard (Claude Code mod)

## Summary
Keeps API keys and tokens out of Claude's context, files and commits: hides them in tool output and asks before writing or committing one.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code behavior mod · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/hamzafer/claude-code-mods — `mods/secret-guard` (reviewed at `22f830d`) |
| Documentation | https://github.com/hamzafer/claude-code-mods#readme |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | OpenCode equivalent: `envsitter-guard` (MIT, OpenCode 2 plugin; listed in awesome-opencode, not reviewed) and MOD-001 CC Safety Net |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Masks secrets in tool results before Claude reads them
- Asks before a file write or commit that contains a secret

## Limitations
- Pattern based: secrets written in plain words can slip through
- Runs with the user's permissions

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-001 (CC Safety Net), MOD-014 (recording-mode).

## Notes
License: MIT. Supports the repository rule of never exposing credentials.
</details>
