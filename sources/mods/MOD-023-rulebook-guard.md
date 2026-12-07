---
id: MOD-023
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# rulebook-guard (Claude Code mod)

## Summary
Writing and git rules: replaces em dashes in prose and asks before `git commit --amend`, an unformatted push or personal details.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code behavior mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/hamzafer/claude-code-mods — `mods/rulebook-guard` (reviewed at `22f830d`) |
| Documentation | https://github.com/hamzafer/claude-code-mods#readme |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | OpenCode equivalent: OpenCode 2 `permissions` rules (ADR-012) |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Prose and git rules

## Limitations
- Overlaps with the permission rules of ADR-012 and the commit hook

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT. Reference: the repository's commit hook and permission rules already cover the git part.
</details>
