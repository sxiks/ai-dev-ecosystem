---
id: MOD-008
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-013]
---

# Filetree (Claude Code mod)

## Summary
File tree with Git status that highlights files as Claude reads or edits them; selecting a file passes its path to Claude.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/data-goblin/claude-code-filetree (reviewed at `ed9ef59`) |
| Documentation | https://github.com/data-goblin/claude-code-filetree#readme |
| Related ADRs | ADR-011, ADR-013 |
| Last review | 2026-12-02 |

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
- Pane with the file tree and Git status
- Highlights files Claude reads or edits

## Adapter Requirements
None on Claude Code. OpenCode equivalent: `opencode-dir-tree-tui` (MOD-011).

## Limitations
- Broad access according to the catalog scan (runs processes, writes files, changes configuration, writes the clipboard): review before installing

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
OpenCode equivalent: MOD-011.

## Notes
License: MIT.

</details>
