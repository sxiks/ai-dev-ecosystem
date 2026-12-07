---
id: MOD-011
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# OpenCode Dir Tree TUI

## Summary
File tree sidebar for the OpenCode terminal with Git changes and quick file actions.

## At a Glance

| | |
|---|---|
| Category | Mods · OpenCode interface plugin · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/aihaipeng/opencode-dir-tree-tui (reviewed at `883cff4`) |
| Documentation | https://github.com/aihaipeng/opencode-dir-tree-tui#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: OpenCode 2 terminal plugin (README; ADR-012) | — |
| Claude Code | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Codex CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the OpenCode plugin API (PLT-001, Plugins) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Sidebar with files and Git changes
- Copy paths, open files and folders

## Adapter Requirements
None on OpenCode. Claude Code equivalent: Filetree (MOD-008).

## Limitations
- Requires OpenCode 2.0 or later; terminal UI only (version 0.5.1 is the OpenCode 1 line and is not used, ADR-012)
- No commits since 2026-10-11

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Claude Code equivalent: MOD-008.

## Notes
License: MIT.

</details>
