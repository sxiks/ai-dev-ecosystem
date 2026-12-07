---
id: PLG-019
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# CLAUDE.md Management (official plugin)

## Summary
Tools to audit and improve CLAUDE.md files and keep project memory current.

## At a Glance

| | |
|---|---|
| Category | Plugins · Claude Code plugin · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/claude-md-management` (reviewed at `e599fbc`) |
| Documentation | https://github.com/anthropics/claude-plugins-official#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | No equivalent: maintain `AGENTS.md` by hand |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | No equivalent: maintain `AGENTS.md` by hand |
| Gemini CLI | Platform-Specific | Claude Code plugin format | No equivalent: maintain `AGENTS.md` by hand |
| Grok Build | Platform-Specific | Claude Code plugin format | No equivalent: maintain `AGENTS.md` by hand |

<details>
<summary>Details</summary>

## Key Features
- Audit of instruction file quality
- Capture of session learnings

## Adapter Requirements
None on Claude Code.

## Limitations
- Focused on CLAUDE.md; this repository uses AGENTS.md as well

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
