---
id: PLG-018
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Hookify (official plugin)

## Summary
Creates hooks that prevent unwanted behaviors by analyzing conversation patterns.

## At a Glance

| | |
|---|---|
| Category | Plugins · Claude Code plugin · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/hookify` (reviewed at `e599fbc`) |
| Documentation | https://github.com/anthropics/claude-plugins-official#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | The platform's own hooks or plugins, written by hand |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | The platform's own hooks or plugins, written by hand |
| Gemini CLI | Platform-Specific | Claude Code plugin format | The platform's own hooks or plugins, written by hand |
| Grok Build | Platform-Specific | Claude Code plugin format | The platform's own hooks or plugins, written by hand |

<details>
<summary>Details</summary>

## Key Features
- Commands and an agent to create hooks from patterns
- Matchers and examples

## Adapter Requirements
None on Claude Code. Hooks it creates can be ported by hand to Codex, Cursor and Gemini CLI hooks.

## Limitations
- Generated hooks must be reviewed before use

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
